from __future__ import annotations

import ast
import json
import operator as op
import os
import random
import secrets
import urllib.error
import urllib.request
from datetime import UTC, datetime, timedelta, timezone
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_login import (
    LoginManager,
    UserMixin,
    current_user,
    login_required,
    login_user,
    logout_user,
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text as sql_text
from werkzeug.security import check_password_hash, generate_password_hash

try:
    from agents import Agent, Runner, function_tool
    AGENTS_AVAILABLE = True
except Exception:  # pragma: no cover - optional dependency in local validation
    Agent = Runner = None

    def function_tool(func):
        return func

    AGENTS_AVAILABLE = False

from data import (
    CONTEST_PHASES,
    EDITAL_MAP,
    EXAM_INFO,
    GUIDE_CARDS,
    LAW_HIGHLIGHTS,
    QUIZ_QUESTIONS,
    RETIFICATION_CHANGES,
    RETIFICATION_INFO,
    STUDY_PLAN,
    SUBJECTS,
    TIE_BREAKER_ORDER,
    UPDATED_SCHEDULE,
)
from exam_content import (
    EDITAL_CHECKLIST,
    EXAM_BLUEPRINT,
    FINAL_SPRINT_PLAN,
    FLASHCARDS_V15,
    LAW_LIBRARY_V15,
    OFFICIAL_SOURCES,
    TAF_OFFICIAL,
    build_question_bank,
    enhance_subjects,
)
from local_history import (
    HISTORY_CHAPTERS,
    HISTORY_FLASHCARDS,
    HISTORY_GLOSSARY,
    HISTORY_OVERVIEW,
    HISTORY_READING_PLAN,
    HISTORY_SOURCES,
    HISTORY_TIMELINE,
    URBAN_CONTEXT,
)


SUBJECTS = enhance_subjects(SUBJECTS)
QUIZ_QUESTIONS = build_question_bank(QUIZ_QUESTIONS)
EDITAL_MAP = [
    {
        "title": subject["title"],
        "slug": subject["slug"],
        "weight": subject.get("weight", ""),
        "priority": subject.get("priority_label", ""),
        "lessons": len(subject["lessons"]),
    }
    for subject in SUBJECTS
]

try:
    SAO_PAULO_TZ = ZoneInfo("America/Sao_Paulo")
except ZoneInfoNotFoundError:
    # Proteção para instalações do Python no Windows sem a base IANA.
    # O Brasil não adota horário de verão desde 2019.
    SAO_PAULO_TZ = timezone(timedelta(hours=-3), name="America/Sao_Paulo")


def _env_flag(name: str, default: bool = False) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "gcm-study-platform-local-dev-key")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///study_platform.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["REMEMBER_COOKIE_HTTPONLY"] = True
app.config["REMEMBER_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = _env_flag("SESSION_COOKIE_SECURE", False)
app.config["REMEMBER_COOKIE_SECURE"] = _env_flag("SESSION_COOKIE_SECURE", False)
app.config["PREFERRED_URL_SCHEME"] = "https" if app.config["SESSION_COOKIE_SECURE"] else "http"
app.config["QUIZ_DEFAULT_LIMIT"] = int(os.environ.get("QUIZ_DEFAULT_LIMIT", "15"))
app.config["QUIZ_MAX_HISTORY"] = int(os.environ.get("QUIZ_MAX_HISTORY", "25"))

AI_PROVIDERS = {"gemini": "Gemini", "openai": "OpenAI", "ollama": "Ollama Local"}
DEFAULT_AI_PROVIDER = os.environ.get("AI_PROVIDER", "gemini").strip().lower()
if DEFAULT_AI_PROVIDER not in AI_PROVIDERS:
    DEFAULT_AI_PROVIDER = "gemini"

GEMINI_MODELS = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.5-pro"]
OPENAI_AGENT_MODELS = ["gpt-5.4-mini", "gpt-5.4", "gpt-5.4-nano", "gpt-4.1"]
OLLAMA_MODELS = ["llama3.2:3b", "gemma3:4b", "qwen2.5:3b", "phi3:mini", "deepseek-r1:1.5b"]
SUPPORTED_AGENT_MODELS = GEMINI_MODELS + OPENAI_AGENT_MODELS + OLLAMA_MODELS
DEFAULT_GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"
if DEFAULT_GEMINI_MODEL not in GEMINI_MODELS:
    DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"
DEFAULT_OPENAI_MODEL = os.environ.get("OPENAI_MODEL", "gpt-5.4-mini").strip() or "gpt-5.4-mini"
if DEFAULT_OPENAI_MODEL not in OPENAI_AGENT_MODELS:
    DEFAULT_OPENAI_MODEL = "gpt-5.4-mini"
DEFAULT_OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2:3b").strip() or "llama3.2:3b"
if DEFAULT_OLLAMA_MODEL not in OLLAMA_MODELS:
    DEFAULT_OLLAMA_MODEL = "llama3.2:3b"
DEFAULT_AGENT_MODEL = DEFAULT_GEMINI_MODEL if DEFAULT_AI_PROVIDER == "gemini" else (DEFAULT_OLLAMA_MODEL if DEFAULT_AI_PROVIDER == "ollama" else DEFAULT_OPENAI_MODEL)
LEGACY_AGENT_MODEL_MAP = {"gpt-5.4-thinking": DEFAULT_OPENAI_MODEL}
AGENT_HISTORY_LIMIT = 16
_ALLOWED_OPERATORS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
    ast.USub: op.neg,
    ast.UAdd: op.pos,
}


db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message = "Faça login para continuar."
login_manager.login_message_category = "warning"


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    completed_lessons = db.Column(db.Text, default="[]", nullable=False)
    completed_topics = db.Column(db.Text, default="[]", nullable=False)
    notes = db.Column(db.Text, default="{}", nullable=False)
    error_bank = db.Column(db.Text, default="[]", nullable=False)
    quiz_history = db.Column(db.Text, default="[]", nullable=False)
    agent_history = db.Column(db.Text, default="[]", nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(UTC), nullable=False)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def get_completed_lessons(self) -> set[str]:
        return _json_set(self.completed_lessons)

    def set_completed_lessons(self, lesson_ids: set[str]) -> None:
        self.completed_lessons = json.dumps(sorted(lesson_ids), ensure_ascii=False)

    def get_completed_topics(self) -> set[str]:
        return _json_set(self.completed_topics)

    def set_completed_topics(self, topic_ids: set[str]) -> None:
        self.completed_topics = json.dumps(sorted(topic_ids), ensure_ascii=False)

    def get_notes(self) -> dict[str, str]:
        data = _json_obj(self.notes)
        return {str(k): str(v) for k, v in data.items() if str(v).strip()}

    def save_note(self, subject_slug: str, note_text: str) -> None:
        notes = self.get_notes()
        cleaned = note_text.strip()
        if cleaned:
            notes[subject_slug] = cleaned
        else:
            notes.pop(subject_slug, None)
        self.notes = json.dumps(notes, ensure_ascii=False)

    def get_error_bank(self) -> set[str]:
        return _json_set(self.error_bank)

    def save_error_bank(self, question_ids: set[str]) -> None:
        self.error_bank = json.dumps(sorted(question_ids), ensure_ascii=False)

    def get_quiz_history(self) -> list[dict[str, Any]]:
        data = _json_list(self.quiz_history)
        return [item for item in data if isinstance(item, dict)]

    def add_quiz_attempt(self, payload: dict[str, Any]) -> None:
        history = self.get_quiz_history()
        history.insert(0, payload)
        self.quiz_history = json.dumps(history[: app.config["QUIZ_MAX_HISTORY"]], ensure_ascii=False)

    def get_agent_history(self) -> list[dict[str, Any]]:
        data = _json_list(self.agent_history)
        return [item for item in data if isinstance(item, dict)]

    def save_agent_history(self, history: list[dict[str, Any]]) -> None:
        self.agent_history = json.dumps(history[:AGENT_HISTORY_LIMIT], ensure_ascii=False)


class SafeMathEvaluator:
    def eval(self, expression: str) -> float:
        tree = ast.parse(expression, mode="eval")
        return self._eval_node(tree.body)

    def _eval_node(self, node):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("A expressão contém valores inválidos.")

        if isinstance(node, ast.BinOp):
            operator_type = type(node.op)
            if operator_type not in _ALLOWED_OPERATORS:
                raise ValueError("Operador não permitido.")
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            return _ALLOWED_OPERATORS[operator_type](left, right)

        if isinstance(node, ast.UnaryOp):
            operator_type = type(node.op)
            if operator_type not in _ALLOWED_OPERATORS:
                raise ValueError("Operador não permitido.")
            operand = self._eval_node(node.operand)
            return _ALLOWED_OPERATORS[operator_type](operand)

        raise ValueError("Expressão inválida.")


@function_tool
def hora_brasil() -> str:
    """Retorna a data e hora atual no fuso horário de São Paulo, Brasil."""
    now = datetime.now(SAO_PAULO_TZ)
    return now.strftime("%d/%m/%Y %H:%M:%S")


@function_tool
def calcular(expressao: str) -> str:
    """Calcula expressões matemáticas simples, como 2+2, 10/5, (3*4)+1 ou 2**3."""
    expression = expressao.strip()
    if not expression:
        return "A expressão está vazia."

    allowed_chars = set("0123456789+-*/().% ")
    if not set(expression) <= allowed_chars:
        return "Use apenas números e os operadores + - * / % ** e parênteses."

    try:
        result = SafeMathEvaluator().eval(expression)
    except ZeroDivisionError:
        return "Não é possível dividir por zero."
    except Exception as exc:  # noqa: BLE001
        return f"Não consegui calcular: {exc}"

    return str(result)


def normalize_ai_provider(provider: str | None) -> str:
    provider = (provider or DEFAULT_AI_PROVIDER).strip().lower()
    return provider if provider in AI_PROVIDERS else DEFAULT_AI_PROVIDER


def normalize_agent_model(model: str, provider: str | None = None) -> str:
    provider = normalize_ai_provider(provider)
    model = (model or "").strip()
    model = LEGACY_AGENT_MODEL_MAP.get(model, model)
    if provider == "gemini":
        allowed_models = GEMINI_MODELS
        default_model = DEFAULT_GEMINI_MODEL
    elif provider == "ollama":
        allowed_models = OLLAMA_MODELS
        default_model = DEFAULT_OLLAMA_MODEL
    else:
        allowed_models = OPENAI_AGENT_MODELS
        default_model = DEFAULT_OPENAI_MODEL
    if model not in allowed_models:
        return default_model
    return model


def _message_text(message: dict[str, Any]) -> str:
    content = message.get("content", "")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict):
                value = item.get("text") or item.get("content") or item.get("value")
                if value:
                    parts.append(str(value))
            elif item is not None:
                parts.append(str(item))
        return "\n".join(parts).strip()
    return str(content or "")


def build_subject_context(subject_slug: str) -> str:
    subject = get_subject(subject_slug) if subject_slug else None
    if not subject:
        return ""

    lesson_titles = ", ".join(lesson["title"] for lesson in subject["lessons"][:6])
    focus_points: list[str] = []
    for lesson in subject["lessons"][:3]:
        focus_points.extend(lesson.get("study_points", [])[:2])

    focus_text = "; ".join(focus_points[:6])
    return (
        f"Matéria atual no site: {subject['title']}. "
        f"Resumo: {subject['summary']} "
        f"Peso/ênfase: {subject.get('weight', '')}. "
        f"Aulas principais: {lesson_titles}. "
        f"Pontos importantes: {focus_text}."
    ).strip()


def build_study_agent(subject_slug: str = "", model: str | None = None) -> Agent | None:
    if not AGENTS_AVAILABLE:
        return None

    subject_context = build_subject_context(subject_slug)
    instructions = (
        "Você é um tutor de estudos em português do Brasil dentro de uma plataforma para concurso da Guarda Municipal. "
        "Explique com clareza, de forma direta e organizada. "
        "Quando fizer sentido, responda em passos curtos, resuma pontos-chave e proponha uma mini revisão final. "
        "Use a ferramenta hora_brasil quando a pergunta envolver data ou hora atual. "
        "Use a ferramenta calcular quando o usuário pedir contas ou expressões matemáticas simples. "
        "Quando o usuário pedir ajuda com prova, foque em entendimento, revisão, exemplos e estratégia de estudo. "
    )
    if subject_context:
        instructions += f" Contexto adicional da matéria aberta no site: {subject_context}"

    return Agent(
        name="Tutor IA da Plataforma",
        model=normalize_agent_model(model or DEFAULT_OPENAI_MODEL, "openai"),
        instructions=instructions,
        tools=[hora_brasil, calcular],
    )


def trim_agent_history(history: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if len(history) <= AGENT_HISTORY_LIMIT:
        return history
    return history[-AGENT_HISTORY_LIMIT:]


def extract_agent_reply_text(result: Any) -> str:
    return str(getattr(result, "final_output", None) or "O agente não retornou texto final nesta execução.")


def build_tutor_instruction(subject_slug: str = "") -> str:
    instruction = (
        "Você é um tutor de estudos em português do Brasil dentro de uma plataforma para concurso da Guarda Municipal. "
        "Explique com clareza, de forma direta e organizada. "
        "Quando fizer sentido, responda em passos curtos, resuma pontos-chave e proponha uma mini revisão final. "
        "Quando o usuário pedir ajuda com prova, foque em entendimento, revisão, exemplos e estratégia de estudo. "
        "Não invente datas do edital; quando falar do cronograma, use apenas os dados apresentados no site ou peça confirmação do edital atualizado."
    )
    subject_context = build_subject_context(subject_slug)
    if subject_context:
        instruction += f" Contexto adicional da matéria aberta no site: {subject_context}"
    return instruction


def call_gemini_tutor(api_key: str, model: str, user_text: str, subject_slug: str, messages: list[dict[str, Any]]) -> str:
    contents: list[dict[str, Any]] = []
    for message in messages[-10:]:
        role = message.get("role")
        text = _message_text(message).strip()
        if not text or role not in {"user", "assistant"}:
            continue
        contents.append({"role": "user" if role == "user" else "model", "parts": [{"text": text}]})

    contents.append({"role": "user", "parts": [{"text": user_text}]})
    payload = {
        "systemInstruction": {"parts": [{"text": build_tutor_instruction(subject_slug)}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.35, "topP": 0.9},
    }
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    request_obj = urllib.request.Request(
        endpoint,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
    )

    try:
        with urllib.request.urlopen(request_obj, timeout=45) as response:
            response_data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Gemini retornou HTTP {exc.code}: {error_body[:500]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Não consegui conectar ao Gemini: {exc.reason}") from exc

    candidates = response_data.get("candidates") or []
    if not candidates:
        feedback = response_data.get("promptFeedback") or {}
        raise RuntimeError(f"Gemini não retornou resposta. Detalhe: {feedback}")

    parts = candidates[0].get("content", {}).get("parts", [])
    text = "\n".join(str(part.get("text", "")) for part in parts if isinstance(part, dict) and part.get("text"))
    return text.strip() or "O Gemini respondeu, mas não retornou texto."


def call_ollama_tutor(model: str, user_text: str, subject_slug: str, messages: list[dict[str, Any]]) -> str:
    """Chama um Ollama rodando localmente. Padrão: http://localhost:11434."""
    prompt_parts = [build_tutor_instruction(subject_slug), ""]
    for message in messages[-8:]:
        role = "Aluno" if message.get("role") == "user" else "Tutor"
        text = _message_text(message).strip()
        if text:
            prompt_parts.append(f"{role}: {text}")
    prompt_parts.append(f"Aluno: {user_text}")
    prompt_parts.append("Tutor:")
    payload = {
        "model": model,
        "prompt": "\n".join(prompt_parts),
        "stream": False,
        "options": {"temperature": 0.35, "top_p": 0.9},
    }
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    endpoint = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/") + "/api/generate"
    request_obj = urllib.request.Request(endpoint, data=body, method="POST", headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request_obj, timeout=90) as response:
            response_data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError("Não consegui conectar ao Ollama. Abra o Ollama no PC e confirme se o modelo foi baixado.") from exc
    return str(response_data.get("response") or "O Ollama respondeu, mas não retornou texto.").strip()

def is_admin_user(user: User) -> bool:
    admin_email = os.environ.get("ADMIN_EMAIL", "").strip().lower()
    admin_username = os.environ.get("ADMIN_USERNAME", "").strip().lower()
    email_match = bool(admin_email and user.email.lower() == admin_email)
    username_match = bool(admin_username and user.username.lower() == admin_username)
    return bool(user.is_authenticated and (email_match or username_match))

def admin_required(view_func):
    def wrapper(*args, **kwargs):
        if not is_admin_user(current_user):
            flash("Acesso restrito ao administrador configurado no servidor.", "danger")
            return redirect(url_for("dashboard"))
        return view_func(*args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper


@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    return db.session.get(User, int(user_id))


def _json_set(raw: str | None) -> set[str]:
    try:
        data = json.loads(raw or "[]")
        return {str(item) for item in data if isinstance(item, (str, int))}
    except json.JSONDecodeError:
        return set()



def _json_obj(raw: str | None) -> dict[str, Any]:
    try:
        data = json.loads(raw or "{}")
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}



def _json_list(raw: str | None) -> list[Any]:
    try:
        data = json.loads(raw or "[]")
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []



def ensure_sqlite_schema() -> None:
    """Add missing columns for users table when opening an older SQLite database."""
    db.create_all()

    engine = db.engine
    if engine.url.get_backend_name() != "sqlite":
        with engine.begin() as connection:
            connection.execute(
                sql_text("ALTER TABLE users ADD COLUMN IF NOT EXISTS completed_topics TEXT NOT NULL DEFAULT '[]'")
            )
        return

    inspector = inspect(engine)
    if not inspector.has_table("users"):
        return

    existing_columns = {column["name"] for column in inspector.get_columns("users")}
    migrations = {
        "completed_lessons": "ALTER TABLE users ADD COLUMN completed_lessons TEXT NOT NULL DEFAULT '[]'",
        "completed_topics": "ALTER TABLE users ADD COLUMN completed_topics TEXT NOT NULL DEFAULT '[]'",
        "notes": "ALTER TABLE users ADD COLUMN notes TEXT NOT NULL DEFAULT '{}'",
        "error_bank": "ALTER TABLE users ADD COLUMN error_bank TEXT NOT NULL DEFAULT '[]'",
        "quiz_history": "ALTER TABLE users ADD COLUMN quiz_history TEXT NOT NULL DEFAULT '[]'",
        "agent_history": "ALTER TABLE users ADD COLUMN agent_history TEXT NOT NULL DEFAULT '[]'",
        "created_at": "ALTER TABLE users ADD COLUMN created_at DATETIME",
    }

    with engine.begin() as connection:
        for column_name, statement in migrations.items():
            if column_name not in existing_columns:
                connection.execute(sql_text(statement))

        connection.execute(sql_text("UPDATE users SET completed_lessons = '[]' WHERE completed_lessons IS NULL"))
        connection.execute(sql_text("UPDATE users SET completed_topics = '[]' WHERE completed_topics IS NULL"))
        connection.execute(sql_text("UPDATE users SET notes = '{}' WHERE notes IS NULL"))
        connection.execute(sql_text("UPDATE users SET error_bank = '[]' WHERE error_bank IS NULL"))
        connection.execute(sql_text("UPDATE users SET quiz_history = '[]' WHERE quiz_history IS NULL"))
        connection.execute(sql_text("UPDATE users SET agent_history = '[]' WHERE agent_history IS NULL"))
        connection.execute(sql_text("UPDATE users SET created_at = CURRENT_TIMESTAMP WHERE created_at IS NULL"))



def get_subject(slug: str) -> dict[str, Any] | None:
    for subject in SUBJECTS:
        if subject["slug"] == slug:
            return subject
    return None



def get_subject_title(slug: str) -> str:
    subject = get_subject(slug)
    return subject["title"] if subject else slug.replace("-", " ").title()



def flatten_questions() -> list[dict[str, Any]]:
    seen_ids: set[str] = set()
    result: list[dict[str, Any]] = []
    for question in QUIZ_QUESTIONS:
        qid = str(question["id"])
        if qid not in seen_ids:
            seen_ids.add(qid)
            result.append(question)
    return result


QUESTION_BANK = flatten_questions()
QUESTION_LOOKUP = {question["id"]: question for question in QUESTION_BANK}
LESSON_LOOKUP = {
    lesson["id"]: {"subject": subject, "lesson": lesson}
    for subject in SUBJECTS
    for lesson in subject["lessons"]
}



def get_csrf_token() -> str:
    token = session.get("_csrf_token")
    if not token:
        token = secrets.token_urlsafe(32)
        session["_csrf_token"] = token
    return token


@app.before_request
def csrf_protect() -> None | Any:
    if request.method != "POST":
        return None

    session_token = session.get("_csrf_token")
    form_token = request.form.get("csrf_token", "")
    if not session_token or not form_token or not secrets.compare_digest(session_token, form_token):
        flash("Sua sessão expirou. Tente enviar o formulário novamente.", "danger")
        return redirect(request.referrer or url_for("index"))
    return None



def subject_progress(user: User | None, subject: dict[str, Any]) -> dict[str, int]:
    completed = user.get_completed_lessons() if user and user.is_authenticated else set()
    lesson_ids = [lesson["id"] for lesson in subject["lessons"]]
    done = sum(1 for lesson_id in lesson_ids if lesson_id in completed)
    total = len(lesson_ids)
    percent = int((done / total) * 100) if total else 0
    return {"done": done, "total": total, "percent": percent}



def global_progress(user: User | None) -> dict[str, int]:
    total_lessons = sum(len(subject["lessons"]) for subject in SUBJECTS)
    completed = user.get_completed_lessons() if user and user.is_authenticated else set()
    done = sum(1 for subject in SUBJECTS for lesson in subject["lessons"] if lesson["id"] in completed)
    percent = int((done / total_lessons) * 100) if total_lessons else 0
    return {"done": done, "total": total_lessons, "percent": percent}


def edital_checklist_progress(user: User | None) -> dict[str, Any]:
    completed = user.get_completed_topics() if user and user.is_authenticated else set()
    groups: list[dict[str, Any]] = []
    total = 0
    done = 0
    for raw_group in EDITAL_CHECKLIST:
        items = []
        for topic_id, title, priority in raw_group["items"]:
            is_done = topic_id in completed
            total += 1
            done += int(is_done)
            items.append(
                {
                    "id": topic_id,
                    "title": title,
                    "priority": priority,
                    "completed": is_done,
                }
            )
        group_done = sum(1 for item in items if item["completed"])
        groups.append(
            {
                **{key: value for key, value in raw_group.items() if key != "items"},
                "items": items,
                "done": group_done,
                "total": len(items),
                "percent": int((group_done / len(items)) * 100) if items else 0,
            }
        )
    return {
        "groups": groups,
        "done": done,
        "total": total,
        "percent": int((done / total) * 100) if total else 0,
    }


def exam_countdown() -> dict[str, Any]:
    now = datetime.now(SAO_PAULO_TZ)
    exam_at = datetime(2026, 8, 2, 9, 15, tzinfo=SAO_PAULO_TZ)
    seconds = int((exam_at - now).total_seconds())
    if seconds <= 0:
        return {
            "status": "finished",
            "label": "A data prevista da prova já passou",
            "days": 0,
            "hours": 0,
        }
    days, remainder = divmod(seconds, 86400)
    hours = remainder // 3600
    return {
        "status": "active",
        "label": f"Faltam {days} dia(s) e {hours} hora(s)",
        "days": days,
        "hours": hours,
    }


def select_official_mock() -> list[dict[str, Any]]:
    selected: list[dict[str, Any]] = []
    for slug, meta in EXAM_BLUEPRINT.items():
        pool = [question for question in QUESTION_BANK if question.get("subject_slug") == slug]
        quantity = int(meta["questions"])
        if len(pool) < quantity:
            raise RuntimeError(
                f"Banco insuficiente em {meta['title']}: {len(pool)} de {quantity} questões."
            )
        selected.extend(random.sample(pool, quantity))
    return selected


def calculate_breakdown(
    questions: list[dict[str, Any]], user_answers: dict[str, str]
) -> tuple[list[dict[str, Any]], float]:
    rows: list[dict[str, Any]] = []
    total_points = 0.0
    for slug, meta in EXAM_BLUEPRINT.items():
        group = [question for question in questions if question.get("subject_slug") == slug]
        correct = sum(1 for question in group if user_answers.get(question["id"]) == question["answer"])
        points = round(correct * float(meta["weight"]), 1)
        total_points += points
        rows.append(
            {
                "slug": slug,
                "title": meta["title"],
                "correct": correct,
                "total": len(group),
                "weight": meta["weight"],
                "points": points,
                "max_points": meta["max_points"],
                "percent": int((correct / len(group)) * 100) if group else 0,
            }
        )
    return rows, round(total_points, 1)


def performance_summary(history: list[dict[str, Any]]) -> list[dict[str, Any]]:
    totals = {
        slug: {"correct": 0, "total": 0, "points": 0.0, "max_points": 0.0}
        for slug in EXAM_BLUEPRINT
    }
    for attempt in history:
        for row in attempt.get("breakdown", []) if isinstance(attempt.get("breakdown"), list) else []:
            slug = row.get("slug")
            if slug not in totals:
                continue
            totals[slug]["correct"] += int(row.get("correct", 0))
            totals[slug]["total"] += int(row.get("total", 0))
            totals[slug]["points"] += float(row.get("points", 0))
            totals[slug]["max_points"] += float(row.get("max_points", 0))

    result = []
    for slug, meta in EXAM_BLUEPRINT.items():
        item = totals[slug]
        percent = int((item["correct"] / item["total"]) * 100) if item["total"] else 0
        result.append(
            {
                "slug": slug,
                "title": meta["title"],
                "correct": item["correct"],
                "total": item["total"],
                "percent": percent,
                "priority": meta["priority"],
            }
        )
    return result



def next_lesson_for_user(user: User) -> dict[str, Any] | None:
    completed = user.get_completed_lessons()
    for subject in SUBJECTS:
        for lesson in subject["lessons"]:
            if lesson["id"] not in completed:
                return {"subject": subject, "lesson": lesson}
    return None



def note_summaries(user: User) -> list[dict[str, str]]:
    result = []
    for slug, note in user.get_notes().items():
        result.append(
            {
                "slug": slug,
                "title": get_subject_title(slug),
                "note": note,
            }
        )
    return result



def recommended_focus(subject_cards: list[dict[str, Any]], error_count: int) -> str:
    pending = [item for item in subject_cards if item["progress"]["percent"] < 100]
    if error_count >= 10:
        return "Hoje vale atacar primeiro o banco de erros antes de abrir matéria nova."
    if pending:
        weakest = sorted(pending, key=lambda item: item["progress"]["percent"])[0]
        return f"Sua matéria mais fraca no momento é {weakest['subject']['title']}."
    return "Você já concluiu tudo. Agora o foco é simulado e revisão espaçada."



def parse_question_ids(raw_ids: list[str]) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for qid in raw_ids:
        if qid in QUESTION_LOOKUP and qid not in seen:
            seen.add(qid)
            result.append(qid)
    return result



def normalize_quantity(raw_value: str) -> int | None:
    if raw_value == "all":
        return None
    if raw_value.isdigit():
        value = int(raw_value)
        if value > 0:
            return value
    return app.config["QUIZ_DEFAULT_LIMIT"]



def select_questions(subject_slug: str = "", source: str = "all", limit: int | None = None) -> list[dict[str, Any]]:
    questions = QUESTION_BANK
    if subject_slug:
        questions = [question for question in questions if question.get("subject_slug") == subject_slug]
    if source == "errors" and current_user.is_authenticated:
        error_ids = current_user.get_error_bank()
        questions = [question for question in questions if question["id"] in error_ids]

    if limit is not None and len(questions) > limit:
        return random.sample(questions, limit)
    return questions



def get_quiz_questions_from_request() -> tuple[list[dict[str, Any]], str, str, str]:
    subject_slug = request.values.get("subject", "").strip()
    source = request.values.get("source", "all").strip() or "all"
    quantity_value = request.values.get("quantity", str(app.config["QUIZ_DEFAULT_LIMIT"])).strip()
    mode = request.values.get("mode", "practice").strip()

    if request.method == "POST":
        question_ids = parse_question_ids(request.form.getlist("question_ids"))
        if question_ids:
            return [QUESTION_LOOKUP[qid] for qid in question_ids], subject_slug, source, quantity_value

    if mode == "official":
        return select_official_mock(), "", "all", "40"

    limit = normalize_quantity(quantity_value)
    questions = select_questions(subject_slug=subject_slug, source=source, limit=limit)
    return questions, subject_slug, source, quantity_value


MATERIAL_CARDS = [
    {"tag": "Edital", "title": "Checklist completo", "text": "Todos os tópicos do Anexo II, com prioridade, peso e marcação individual de estudo.", "endpoint": "edital_checklist"},
    {"tag": "Leitura local", "title": "História completa de Pouso Alegre", "text": "Contexto cronológico, linha do tempo, formação administrativa, geografia urbana e fontes oficiais.", "endpoint": "local_history_guide"},
    {"tag": "Reta final", "title": "Revisão para imprimir", "text": "Resumo de alto rendimento e plano dos últimos dias, em formato econômico para impressão.", "endpoint": "final_review"},
    {"tag": "Trilha", "title": "Missões de estudo", "text": "Ordem guiada para estudar legislação, português, lógica, informática e história local sem se perder.", "endpoint": "mission_path"},
    {"tag": "Lei seca", "title": "Biblioteca de leis", "text": "Leis comentadas em linguagem simples, com pontos para grifar e como costumam cair em prova.", "endpoint": "law_library"},
    {"tag": "Memorização", "title": "Flashcards", "text": "Cartões rápidos para revisar artigos, conceitos, datas e palavras-chave antes dos simulados.", "endpoint": "flashcards"},
    {"tag": "Prova", "title": "Simulado IBGP", "text": "Atalhos de treino por bloco e simulado geral com banco de erros automático.", "endpoint": "deep_simulado"},
    {"tag": "Físico", "title": "Preparação TAF", "text": "Plano base para corrida, força e mobilidade, com controle semanal manual.", "endpoint": "taf"},
    {"tag": "IA", "title": "Tutor especialista", "text": "Use o Tutor IA para pedir resumos, questões, explicação de artigos e revisão de erros.", "endpoint": "ai_tutor"},
    {"tag": "Oficial", "title": "Fontes conferidas", "text": "Acesso direto ao edital, conteúdo programático, TAF, leis municipais e dados oficiais.", "endpoint": "official_sources"},
]

STUDY_SEQUENCE = [
    {"title": "1. Ler a base", "text": "Abra uma matéria, leia a teoria curta e marque apenas o que realmente entendeu."},
    {"title": "2. Fixar por flashcards", "text": "Revise perguntas rápidas da mesma matéria no mesmo dia e novamente depois de 48 horas."},
    {"title": "3. Resolver questões", "text": "Faça blocos de 10 a 20 questões. Todo erro vira material obrigatório de revisão."},
    {"title": "4. Simular pressão", "text": "Quando fechar a base, use simulado geral cronometrado e corrija por disciplina."},
    {"title": "5. Manter o TAF", "text": "Não deixe preparo físico para o final; registre corrida, força e descanso toda semana."},
]

MISSIONS = [
    {"level": "Base", "title": "Português de prova", "goal": "Dominar interpretação, pontuação, concordância e leitura de comando.", "subject": "portugues", "deck": "portugues", "tasks": ["Ler interpretação de texto", "Treinar palavras restritivas", "Fazer 10 questões"]},
    {"level": "Base", "title": "Raciocínio rápido", "goal": "Ganhar segurança em lógica, porcentagem, proporção e sequências.", "subject": "logica", "deck": "logica", "tasks": ["Revisar operações", "Resolver sequências", "Cronometrar questões fáceis"]},
    {"level": "Base", "title": "Informática essencial", "goal": "Fixar Windows, internet, segurança e pacote de escritório.", "subject": "informatica", "deck": "informatica", "tasks": ["Revisar atalhos", "Comparar navegador/e-mail", "Treinar segurança digital"]},
    {"level": "Local", "title": "Pouso Alegre", "goal": "Memorizar história local, geografia urbana e características do município.", "subject": "historia-geografia", "deck": "pouso-alegre", "tasks": ["Montar linha do tempo", "Revisar pontos geográficos", "Criar resumo de bairros e vias"]},
    {"level": "Lei", "title": "Constituição e segurança pública", "goal": "Entender direitos fundamentais, administração pública e art. 144.", "subject": "especificos", "deck": "legislacao", "tasks": ["Grifar princípios", "Explicar art. 144", "Treinar situações práticas"]},
    {"level": "Lei", "title": "Estatuto das Guardas", "goal": "Fixar competências, princípios mínimos e atuação preventiva da GCM.", "subject": "especificos", "deck": "legislacao", "tasks": ["Ler Lei 13.022", "Memorizar competências", "Resolver questões de caso"]},
    {"level": "Revisão", "title": "Banco de erros", "goal": "Eliminar padrões de erro antes de avançar para simulado completo.", "subject": "", "deck": "all", "tasks": ["Separar erro por motivo", "Refazer questões", "Pedir explicação ao Tutor IA"]},
]

LAW_LIBRARY = [
    {"kind": "Constituição", "title": "CF/88: direitos, administração e segurança pública", "why": "É a base de legalidade da atuação pública e da segurança municipal.", "tags": ["art. 5º", "art. 37", "art. 144"], "points": ["Legalidade e devido processo", "Princípios da Administração Pública", "Segurança pública e papel municipal"], "exam_tip": "A banca costuma trocar palavras como poderá/deverá, competência/finalidade e direito/dever."},
    {"kind": "Lei Federal", "title": "Lei 13.022/2014: Estatuto Geral das Guardas Municipais", "why": "É o coração da preparação específica para Guarda Municipal.", "tags": ["competências", "princípios", "controle"], "points": ["Proteção de bens, serviços e instalações", "Atuação preventiva", "Respeito aos direitos humanos", "Integração com órgãos de segurança"], "exam_tip": "Treine questões que descrevem uma ocorrência e perguntam se a conduta cabe à GCM."},
    {"kind": "Direitos Humanos", "title": "Dignidade, uso proporcional da força e proteção de vulneráveis", "why": "Define limites de abordagem e atendimento ao cidadão.", "tags": ["dignidade", "proporcionalidade", "vulneráveis"], "points": ["Necessidade", "Proporcionalidade", "Não discriminação", "Proteção integral"], "exam_tip": "Questões costumam cobrar excesso, omissão e dever de proteção."},
    {"kind": "Trânsito", "title": "Código de Trânsito Brasileiro aplicado", "why": "A GCM pode atuar em apoio e fiscalização conforme convênios e normas locais.", "tags": ["CTB", "fiscalização", "circulação"], "points": ["Normas gerais de circulação", "Infrações comuns", "Competência e sinalização"], "exam_tip": "Cuidado com perguntas que misturam competência municipal com competência estadual/federal."},
    {"kind": "Municipal", "title": "Lei Orgânica e normas locais", "why": "A prova pode valorizar organização municipal, serviços públicos e realidade de Pouso Alegre.", "tags": ["município", "administração", "serviços"], "points": ["Competências municipais", "Estrutura administrativa", "Serviços e patrimônio público"], "exam_tip": "Monte resumos por tema, não apenas por artigo."},
    {"kind": "Local", "title": "História e geografia de Pouso Alegre", "why": "É o diferencial local e ajuda na interpretação de contexto urbano.", "tags": ["história", "geografia", "cidade"], "points": ["Formação histórica", "Localização e vias", "Economia e desenvolvimento urbano"], "exam_tip": "Crie linha do tempo e relacione fatos locais com mapas e bairros."},
]

FLASHCARD_DECKS = [
    {"slug": "portugues", "title": "Português"}, {"slug": "logica", "title": "Raciocínio"},
    {"slug": "informatica", "title": "Informática"}, {"slug": "pouso-alegre", "title": "Pouso Alegre"},
    {"slug": "legislacao", "title": "Legislação GCM"},
]
FLASHCARDS = [
    {"deck_slug": "portugues", "deck": "Português", "q": "O que fazer antes de olhar alternativas?", "a": "Ler o texto e identificar tema, tese, comando e palavras de restrição."},
    {"deck_slug": "portugues", "deck": "Português", "q": "Palavras como 'sempre' e 'nunca' exigem qual cuidado?", "a": "Elas tornam a alternativa absoluta; muitas vezes são usadas para criar pegadinhas."},
    {"deck_slug": "logica", "deck": "Raciocínio", "q": "Como atacar porcentagem em concurso?", "a": "Transforme porcentagem em fração ou decimal e identifique a base do cálculo."},
    {"deck_slug": "informatica", "deck": "Informática", "q": "Qual diferença básica entre navegador e buscador?", "a": "Navegador acessa sites; buscador localiza páginas na internet."},
    {"deck_slug": "pouso-alegre", "deck": "Pouso Alegre", "q": "Como estudar história local sem decorar tudo?", "a": "Organize em linha do tempo: origem, crescimento urbano, economia, vias e instituições."},
    {"deck_slug": "legislacao", "deck": "Legislação", "q": "Quais princípios devem guiar a atuação da GCM?", "a": "Legalidade, proteção dos direitos humanos, prevenção, proporcionalidade e interesse público."},
    {"deck_slug": "legislacao", "deck": "Legislação", "q": "O que diz a ideia central da Lei 13.022/2014?", "a": "Regula normas gerais das Guardas Municipais e sua atuação preventiva na proteção municipal."},
    {"deck_slug": "legislacao", "deck": "Legislação", "q": "Por que o art. 37 da Constituição é importante?", "a": "Traz os princípios da Administração Pública: legalidade, impessoalidade, moralidade, publicidade e eficiência."},
]

TAF_PLAN = [
    {"frequency": "3x por semana", "title": "Corrida progressiva", "goal": "Melhorar resistência sem exagerar no início.", "steps": ["Aquecimento leve", "Alternar corrida e caminhada", "Registrar distância e tempo", "Aumentar volume aos poucos"]},
    {"frequency": "2x por semana", "title": "Força geral", "goal": "Preparar membros superiores, core e pernas.", "steps": ["Flexões adaptadas", "Agachamentos", "Prancha", "Abdominais controlados"]},
    {"frequency": "Diário leve", "title": "Mobilidade e recuperação", "goal": "Evitar dor e manter constância.", "steps": ["Alongamento leve", "Sono regular", "Hidratação", "Descanso ativo"]},
]

SIMULADO_BLOCKS = [
    {"focus": "Prova real", "title": "Simulado oficial de 40 questões", "text": "Distribuição e pesos idênticos ao edital, com nota de 0 a 100.", "subject": "", "quantity": "40", "mode": "official"},
    {"focus": "Base", "title": "Português", "text": "Treino rápido para leitura e gramática.", "subject": "portugues", "quantity": "15"},
    {"focus": "Exatas", "title": "Raciocínio", "text": "Questões cronometradas para ganhar velocidade.", "subject": "logica", "quantity": "15"},
    {"focus": "Local", "title": "História e geografia", "text": "Bloco para memorizar Pouso Alegre.", "subject": "historia-geografia", "quantity": "15"},
    {"focus": "Lei", "title": "Conhecimentos específicos", "text": "Treino forte de legislação e atuação da GCM.", "subject": "especificos", "quantity": "20"},
    {"focus": "Correção", "title": "Banco de erros", "text": "Refaça apenas o que você errou.", "subject": "", "quantity": "all"},
]

# A versão V15 substitui os resumos genéricos por materiais vinculados ao
# conteúdo programático oficial.
LAW_LIBRARY = LAW_LIBRARY_V15
FLASHCARDS = [
    {"deck_slug": slug, "deck": deck, "q": question, "a": answer}
    for slug, deck, question, answer in FLASHCARDS_V15 + HISTORY_FLASHCARDS
]


@app.context_processor
def inject_globals() -> dict[str, Any]:
    progress = global_progress(current_user) if current_user.is_authenticated else {"done": 0, "total": 0, "percent": 0}
    return {
        "year": datetime.now(UTC).year,
        "global_progress": progress,
        "exam_info": EXAM_INFO,
        "csrf_token": get_csrf_token,
        "agent_available": AGENTS_AVAILABLE,
        "agent_models": SUPPORTED_AGENT_MODELS,
        "gemini_models": GEMINI_MODELS,
        "openai_agent_models": OPENAI_AGENT_MODELS,
        "ollama_models": OLLAMA_MODELS,
        "ai_providers": AI_PROVIDERS,
        "default_ai_provider": DEFAULT_AI_PROVIDER,
        "default_agent_model": DEFAULT_AGENT_MODEL,
        "retification_info": RETIFICATION_INFO,
        "exam_blueprint": EXAM_BLUEPRINT,
        "exam_countdown": exam_countdown(),
        "is_admin": is_admin_user(current_user) if current_user.is_authenticated else False,
    }


@app.route("/")
def index():
    subject_cards = [
        {"subject": subject, "progress": subject_progress(current_user if current_user.is_authenticated else None, subject)}
        for subject in SUBJECTS
    ]
    next_lesson = next_lesson_for_user(current_user) if current_user.is_authenticated else None
    return render_template(
        "index.html",
        subjects=SUBJECTS,
        subject_cards=subject_cards,
        edital_map=EDITAL_MAP,
        guide_cards=GUIDE_CARDS,
        law_highlights=LAW_HIGHLIGHTS,
        next_lesson=next_lesson,
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not email or not password:
            flash("Preencha todos os campos.", "danger")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("As senhas não coincidem.", "danger")
            return redirect(url_for("register"))

        if len(password) < 6:
            flash("A senha precisa ter pelo menos 6 caracteres.", "danger")
            return redirect(url_for("register"))

        existing_user = User.query.filter((User.username == username) | (User.email == email)).first()
        if existing_user:
            flash("Usuário ou e-mail já cadastrados.", "danger")
            return redirect(url_for("register"))

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        login_user(user, remember=True)
        flash("Conta criada com sucesso.", "success")
        return redirect(url_for("dashboard"))

    return render_template("register.html", law_highlights=LAW_HIGHLIGHTS[:3])


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        login_value = request.form.get("login", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter((User.email == login_value.lower()) | (User.username == login_value)).first()

        if user and user.check_password(password):
            login_user(user, remember=True)
            flash("Login realizado com sucesso.", "success")
            return redirect(url_for("dashboard"))

        flash("Usuário/e-mail ou senha inválidos.", "danger")
        return redirect(url_for("login"))

    return render_template("login.html", law_highlights=LAW_HIGHLIGHTS[:3])


@app.post("/logout")
@login_required
def logout():
    logout_user()
    flash("Você saiu da plataforma.", "info")
    return redirect(url_for("index"))


@app.route("/dashboard")
@login_required
def dashboard():
    subject_cards: list[dict[str, Any]] = []
    for subject in SUBJECTS:
        progress = subject_progress(current_user, subject)
        subject_cards.append({"subject": subject, "progress": progress})

    quiz_history = current_user.get_quiz_history()
    error_questions = [QUESTION_LOOKUP[qid] for qid in current_user.get_error_bank() if qid in QUESTION_LOOKUP]
    notes = note_summaries(current_user)

    strongest = sorted(subject_cards, key=lambda item: item["progress"]["percent"], reverse=True)[:3]
    weakest = sorted(subject_cards, key=lambda item: item["progress"]["percent"])[:3]
    next_lesson = next_lesson_for_user(current_user)
    average_score = int(sum(item.get("percent", 0) for item in quiz_history) / len(quiz_history)) if quiz_history else 0
    focus_message = recommended_focus(subject_cards, len(error_questions))
    checklist = edital_checklist_progress(current_user)
    performance = performance_summary(quiz_history)

    return render_template(
        "dashboard.html",
        subject_cards=subject_cards,
        strongest=strongest,
        weakest=weakest,
        notes=notes,
        study_plan=STUDY_PLAN,
        quiz_history=quiz_history,
        error_questions=error_questions[:8],
        law_highlights=LAW_HIGHLIGHTS,
        next_lesson=next_lesson,
        average_score=average_score,
        completed_subjects=sum(1 for item in subject_cards if item["progress"]["percent"] == 100),
        focus_message=focus_message,
        checklist=checklist,
        performance=performance,
        question_count=len(QUESTION_BANK),
    )


@app.get("/continue-study")
@login_required
def continue_study():
    next_lesson = next_lesson_for_user(current_user)
    if not next_lesson:
        flash("Você já concluiu todas as aulas. Agora o foco é revisão e simulado.", "success")
        return redirect(url_for("dashboard"))
    return redirect(url_for("subject_detail", slug=next_lesson["subject"]["slug"], _anchor=next_lesson["lesson"]["id"]))


@app.route("/guide")
@login_required
def guide():
    return render_template("guide.html", guide_cards=GUIDE_CARDS, law_highlights=LAW_HIGHLIGHTS, edital_map=EDITAL_MAP)


@app.route("/retificacao")
@login_required
def retification():
    return render_template(
        "retification.html",
        retification_info=RETIFICATION_INFO,
        retification_changes=RETIFICATION_CHANGES,
        updated_schedule=UPDATED_SCHEDULE,
        tie_breaker_order=TIE_BREAKER_ORDER,
        contest_phases=CONTEST_PHASES,
    )


@app.route("/edital")
@login_required
def edital_checklist():
    return render_template(
        "edital_checklist.html",
        checklist=edital_checklist_progress(current_user),
        blueprint=EXAM_BLUEPRINT,
    )


@app.post("/edital/toggle/<topic_id>")
@login_required
def toggle_edital_topic(topic_id: str):
    valid_ids = {
        item_id
        for group in EDITAL_CHECKLIST
        for item_id, _title, _priority in group["items"]
    }
    if topic_id not in valid_ids:
        flash("Tópico do edital não encontrado.", "danger")
        return redirect(url_for("edital_checklist"))

    completed = current_user.get_completed_topics()
    if topic_id in completed:
        completed.remove(topic_id)
    else:
        completed.add(topic_id)
    current_user.set_completed_topics(completed)
    db.session.commit()
    return redirect(request.referrer or url_for("edital_checklist"))


@app.route("/revisao-final")
@login_required
def final_review():
    return render_template(
        "final_review.html",
        sprint_plan=FINAL_SPRINT_PLAN,
        laws=LAW_LIBRARY,
        blueprint=EXAM_BLUEPRINT,
        checklist=edital_checklist_progress(current_user),
    )


@app.route("/fontes-oficiais")
@login_required
def official_sources():
    return render_template("official_sources.html", sources=OFFICIAL_SOURCES)


@app.route("/historia-pouso-alegre")
@login_required
def local_history_guide():
    return render_template(
        "local_history.html",
        overview=HISTORY_OVERVIEW,
        reading_plan=HISTORY_READING_PLAN,
        timeline=HISTORY_TIMELINE,
        chapters=HISTORY_CHAPTERS,
        urban_context=URBAN_CONTEXT,
        glossary=HISTORY_GLOSSARY,
        sources=HISTORY_SOURCES,
        local_question_count=sum(
            1 for question in QUESTION_BANK if question.get("subject_slug") == "historia-geografia"
        ),
    )


@app.route("/subject/<slug>", methods=["GET", "POST"])
@login_required
def subject_detail(slug: str):
    subject = get_subject(slug)
    if not subject:
        flash("Matéria não encontrada.", "danger")
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        note_text = request.form.get("note", "")
        current_user.save_note(slug, note_text)
        db.session.commit()
        flash("Anotações salvas.", "success")
        return redirect(url_for("subject_detail", slug=slug))

    completed = current_user.get_completed_lessons()
    note_text = current_user.get_notes().get(slug, "")
    progress = subject_progress(current_user, subject)
    next_lesson = next_lesson_for_user(current_user)

    return render_template(
        "subject.html",
        subject=subject,
        completed=completed,
        note_text=note_text,
        progress=progress,
        next_lesson=next_lesson,
    )


@app.post("/subject/<slug>/toggle/<lesson_id>")
@login_required
def toggle_lesson(slug: str, lesson_id: str):
    subject = get_subject(slug)
    if not subject:
        flash("Matéria não encontrada.", "danger")
        return redirect(url_for("dashboard"))

    lesson_ids = {lesson["id"] for lesson in subject["lessons"]}
    if lesson_id not in lesson_ids:
        flash("Aula não encontrada.", "danger")
        return redirect(url_for("subject_detail", slug=slug))

    completed = current_user.get_completed_lessons()
    if lesson_id in completed:
        completed.remove(lesson_id)
        flash("Aula desmarcada.", "info")
    else:
        completed.add(lesson_id)
        flash("Aula marcada como concluída.", "success")

    current_user.set_completed_lessons(completed)
    db.session.commit()
    return redirect(url_for("subject_detail", slug=slug, _anchor=lesson_id))


@app.route("/materiais")
@login_required
def materials():
    cards = [{**card, "url": url_for(card["endpoint"])} for card in MATERIAL_CARDS]
    return render_template("materials.html", material_cards=cards, study_sequence=STUDY_SEQUENCE)


@app.route("/trilha-gcm")
@login_required
def mission_path():
    return render_template("mission_path.html", missions=MISSIONS)


@app.route("/biblioteca-leis")
@login_required
def law_library():
    return render_template("law_library.html", laws=LAW_LIBRARY)


@app.route("/flashcards")
@login_required
def flashcards():
    deck = request.args.get("deck", "all").strip() or "all"
    cards = FLASHCARDS if deck == "all" else [card for card in FLASHCARDS if card["deck_slug"] == deck]
    return render_template("flashcards.html", decks=FLASHCARD_DECKS, cards=cards, current_deck=deck)


@app.route("/taf")
@login_required
def taf():
    return render_template("taf.html", taf=TAF_OFFICIAL)


@app.route("/simulado-ibgp")
@login_required
def deep_simulado():
    return render_template("deep_simulado.html", simulado_blocks=SIMULADO_BLOCKS)


@app.route("/plan")
@login_required
def plan():
    return render_template("plan.html", study_plan=STUDY_PLAN, law_highlights=LAW_HIGHLIGHTS, edital_map=EDITAL_MAP)


@app.route("/quiz", methods=["GET", "POST"])
@login_required
def quiz():
    questions, subject_slug, source, quantity_value = get_quiz_questions_from_request()
    quiz_mode = request.values.get("mode", "practice").strip()
    score = None
    user_answers: dict[str, str] = {}
    wrong_questions: list[dict[str, Any]] = []
    elapsed_seconds = request.form.get("elapsed_seconds", "")

    if request.method == "POST" and questions:
        correct = 0
        wrong_ids = set(current_user.get_error_bank())
        for question in questions:
            answer = request.form.get(question["id"], "")
            user_answers[question["id"]] = answer
            if answer == question["answer"]:
                correct += 1
                wrong_ids.discard(question["id"])
            else:
                wrong_questions.append(question)
                wrong_ids.add(question["id"])

        current_user.save_error_bank(wrong_ids)
        breakdown, weighted_points = calculate_breakdown(questions, user_answers)
        score = {
            "correct": correct,
            "total": len(questions),
            "percent": int(weighted_points) if quiz_mode == "official" else (int((correct / len(questions)) * 100) if questions else 0),
            "elapsed_seconds": int(elapsed_seconds or 0) if str(elapsed_seconds).isdigit() else 0,
            "points": weighted_points if quiz_mode == "official" else None,
            "approved": weighted_points >= 50 if quiz_mode == "official" else None,
            "breakdown": breakdown,
        }
        current_user.add_quiz_attempt(
            {
                "timestamp": datetime.now(UTC).strftime("%d/%m/%Y %H:%M"),
                "subject": (
                    "Simulado oficial — 40 questões"
                    if quiz_mode == "official"
                    else (get_subject(subject_slug)["title"] if subject_slug and get_subject(subject_slug) else "Simulado geral")
                ),
                "source": "Banco de erros" if source == "errors" else "Banco principal",
                "correct": score["correct"],
                "total": score["total"],
                "percent": score["percent"],
                "quantity": len(questions),
                "mode": quiz_mode,
                "points": score["points"],
                "breakdown": breakdown,
            }
        )
        db.session.commit()
        flash("Simulado corrigido e banco de erros atualizado.", "success")

    selected_subject = get_subject(subject_slug) if subject_slug else None
    return render_template(
        "quiz.html",
        questions=questions,
        score=score,
        user_answers=user_answers,
        wrong_questions=wrong_questions,
        selected_subject=selected_subject,
        selected_subject_slug=subject_slug,
        selected_source=source,
        selected_quantity=quantity_value,
        subject_options=SUBJECTS,
        quiz_mode=quiz_mode,
    )


@app.route("/review-errors")
@login_required
def review_errors():
    question_ids = current_user.get_error_bank()
    questions = [QUESTION_LOOKUP[qid] for qid in question_ids if qid in QUESTION_LOOKUP]
    return render_template("review.html", questions=questions)


@app.post("/review-errors/remove/<question_id>")
@login_required
def remove_error_item(question_id: str):
    error_bank = current_user.get_error_bank()
    if question_id in error_bank:
        error_bank.remove(question_id)
        current_user.save_error_bank(error_bank)
        db.session.commit()
        flash("Questão removida do banco de erros.", "success")
    else:
        flash("Essa questão já não estava no banco de erros.", "info")
    return redirect(url_for("review_errors"))


@app.post("/review-errors/clear")
@login_required
def clear_error_bank():
    current_user.save_error_bank(set())
    db.session.commit()
    flash("Banco de erros limpo.", "info")
    return redirect(url_for("review_errors"))


@app.post("/reset-progress")
@login_required
def reset_progress():
    current_user.set_completed_lessons(set())
    current_user.set_completed_topics(set())
    current_user.notes = "{}"
    current_user.error_bank = "[]"
    current_user.quiz_history = "[]"
    current_user.agent_history = "[]"
    db.session.commit()
    flash("Seu progresso, suas anotações e seu histórico foram resetados.", "warning")
    return redirect(url_for("dashboard"))


@app.route("/configuracao-ia")
@login_required
def ai_config():
    provider = normalize_ai_provider(request.args.get("provider", DEFAULT_AI_PROVIDER))
    model = normalize_agent_model(request.args.get("model", DEFAULT_AGENT_MODEL), provider)
    return render_template(
        "ai_config.html",
        current_provider=provider,
        current_model=model,
    )


@app.route("/tutor-ia", methods=["GET", "POST"])
@login_required
def ai_tutor():
    subject_slug = request.values.get("subject", "").strip()
    selected_subject = get_subject(subject_slug) if subject_slug else None
    messages = current_user.get_agent_history()
    current_provider = normalize_ai_provider(request.values.get("provider", DEFAULT_AI_PROVIDER))
    current_model = normalize_agent_model(request.values.get("model", DEFAULT_AGENT_MODEL), current_provider)

    if request.method == "POST":
        action = request.form.get("action", "send")

        if action == "clear":
            current_user.save_agent_history([])
            db.session.commit()
            flash("Conversa do tutor apagada.", "info")
            return redirect(url_for("ai_tutor", subject=subject_slug or None, provider=current_provider, model=current_model))

        current_provider = normalize_ai_provider(request.form.get("provider", DEFAULT_AI_PROVIDER))
        current_model = normalize_agent_model(request.form.get("model", DEFAULT_AGENT_MODEL), current_provider)
        env_key_name = "GEMINI_API_KEY" if current_provider == "gemini" else ("" if current_provider == "ollama" else "OPENAI_API_KEY")
        api_key = request.form.get("api_key", "").strip() or (os.environ.get(env_key_name, "").strip() if env_key_name else "")
        user_text = request.form.get("message", "").strip()

        if current_provider == "openai" and not AGENTS_AVAILABLE:
            flash("O pacote openai-agents não está instalado no ambiente do site. Instale as dependências e tente de novo.", "danger")
            return redirect(url_for("ai_tutor", subject=subject_slug or None, provider=current_provider, model=current_model))

        if current_provider != "ollama" and not api_key:
            flash(f"Cole sua chave da API ou configure {env_key_name} no servidor.", "danger")
            return redirect(url_for("ai_tutor", subject=subject_slug or None, provider=current_provider, model=current_model))

        if not user_text:
            flash("Digite uma pergunta para o tutor.", "warning")
            return redirect(url_for("ai_tutor", subject=subject_slug or None, provider=current_provider, model=current_model))

        try:
            if current_provider == "gemini":
                reply_text = call_gemini_tutor(api_key, current_model, user_text, subject_slug, messages)
                history = trim_agent_history(messages + [{"role": "user", "content": user_text}, {"role": "assistant", "content": reply_text}])
            elif current_provider == "ollama":
                reply_text = call_ollama_tutor(current_model, user_text, subject_slug, messages)
                history = trim_agent_history(messages + [{"role": "user", "content": user_text}, {"role": "assistant", "content": reply_text}])
            else:
                os.environ["OPENAI_API_KEY"] = api_key
                agent = build_study_agent(subject_slug, current_model)
                if agent is None:
                    raise RuntimeError("Dependência do agente indisponível no servidor.")

                run_input: str | list[dict[str, Any]]
                run_input = user_text if not messages else messages + [{"role": "user", "content": user_text}]
                result = Runner.run_sync(agent, run_input)
                history = trim_agent_history(result.to_input_list())

            current_user.save_agent_history(history)
            db.session.commit()
            flash("Resposta do tutor recebida.", "success")
            return redirect(url_for("ai_tutor", subject=subject_slug or None, provider=current_provider, model=current_model))
        except Exception as exc:  # noqa: BLE001
            flash(f"Falha ao executar o tutor IA: {exc}", "danger")
            return redirect(url_for("ai_tutor", subject=subject_slug or None, provider=current_provider, model=current_model))

    subject_prompts = []
    if selected_subject:
        subject_prompts = [
            f"Me explique {selected_subject['title']} de forma simples.",
            f"Monte uma revisão rápida de {selected_subject['title']} para concurso.",
            f"Crie 5 perguntas estilo banca sobre {selected_subject['title']}.",
            f"Quais erros mais comuns eu posso cometer em {selected_subject['title']}?",
        ]

    return render_template(
        "ai_tutor.html",
        messages=messages,
        selected_subject=selected_subject,
        selected_subject_slug=subject_slug,
        current_provider=current_provider,
        current_model=current_model,
        subject_options=SUBJECTS,
        subject_prompts=subject_prompts,
    )


@app.route("/admin")
@login_required
@admin_required
def admin_panel():
    users = User.query.order_by(User.created_at.desc()).all()
    total_lessons = sum(len(subject["lessons"]) for subject in SUBJECTS)
    rows = []
    for user in users:
        completed_count = len(user.get_completed_lessons())
        history = user.get_quiz_history()
        avg = int(sum(item.get("percent", 0) for item in history) / len(history)) if history else 0
        rows.append({
            "username": user.username,
            "email": user.email,
            "progress": int((completed_count / total_lessons) * 100) if total_lessons else 0,
            "errors": len(user.get_error_bank()),
            "attempts": len(history),
            "average": avg,
            "created_at": user.created_at.strftime("%d/%m/%Y") if user.created_at else "-",
        })
    return render_template(
        "admin.html",
        rows=rows,
        total_users=len(rows),
        total_subjects=len(SUBJECTS),
        total_lessons=total_lessons,
        total_questions=len(QUESTION_BANK),
    )


@app.route("/health")
def health():
    try:
        db.session.execute(sql_text("SELECT 1"))
        db_ok = True
    except Exception:
        db_ok = False

    return {
        "status": "ok" if db_ok else "degraded",
        "app": "gcm-study-platform-v15",
        "database": "ok" if db_ok else "error",
    }


with app.app_context():
    ensure_sqlite_schema()


if __name__ == "__main__":
    app.run(debug=_env_flag("FLASK_DEBUG", True))
