# Análise e melhorias — V15

## Diagnóstico da versão recebida

- A estrutura Flask era boa e já possuía login, progresso, banco de erros e simulados.
- O banco tinha 47 questões, mas 28 estavam sem `subject_slug`. Por isso, desapareciam ao filtrar por matéria.
- Conhecimentos Específicos valem 45 pontos, porém apenas duas questões estavam corretamente associadas ao filtro dessa disciplina.
- Várias aulas tinham apenas tópicos, sem leitura guiada.
- O simulado geral calculava percentual simples e não reproduzia os pesos do edital.
- O TAF era genérico e não mostrava exercícios, execução nem índices eliminatórios oficiais.
- O checklist não permitia confirmar se todo o Anexo II havia sido coberto.
- O usuário `admin` podia obter acesso administrativo apenas pelo nome, o que não era seguro.

## Melhorias implementadas

- Normalização das questões antigas e associação correta às cinco disciplinas.
- Ampliação do banco para mais de 100 questões comentadas.
- Checklist integral do conteúdo programático.
- Aulas novas e complementação das leituras que estavam vazias.
- Simulado oficial com 10/5/5/5/15 questões, pesos 2,5/2/2/2/3 e nota de 0 a 100.
- Diagnóstico por disciplina e persistência no histórico.
- Cronômetro regressivo de quatro horas no modo prova.
- Aviso antes de corrigir questões não respondidas.
- Revisão final imprimível e plano dos últimos dias.
- Biblioteca baseada nas leis expressamente citadas no edital.
- Fontes oficiais acessíveis pelo sistema.
- TAF refeito conforme o Anexo V.
- Administrador somente por variável de ambiente explícita.
- Dependência pesada do Tutor OpenAI movida para instalação opcional.

## Estratégia recomendada

O edital exige 50 pontos para aprovação na prova objetiva, mas isso é apenas a linha de eliminação. A meta de treino sugerida é 70 pontos ou mais.

1. Priorize Conhecimentos Específicos, pois valem 45 pontos.
2. Preserve Português, que vale 25 pontos.
3. Use as três matérias de 10 pontos para ganhar segurança e evitar perdas fáceis.
4. Faça um simulado oficial por dia na reta final, corrigindo profundamente os erros.
5. Não marque tópico como dominado apenas por leitura; confirme por questões.
