# Simulador de Squad C-Level

Este é um projeto em Python para simular um comitê executivo (squad C-level) usando o **Google Antigravity SDK**. Ele carrega as personas específicas de cada C-level do sistema (`vision-chief`, `coo-orchestrator`, `cto-architect`, etc.) e permite que o **CEO (Vision Chief)** delegue e orquestre os subagentes especializados de forma dinâmica.

## Estrutura do Projeto

- `squad.py`: O script principal em Python que configura e executa o comitê C-Level.
- `skills/`: Pasta contendo as definições de personas e frameworks de cada C-Level (`SKILL.md`). Você pode editá-las localmente para personalizar as respostas de cada executivo e manter o controle de versão no GitHub.
- `requirements.txt`: Dependências do projeto.
- `README.md`: Este arquivo explicativo.

## Configuração do Ambiente

1. Certifique-se de definir a variável de ambiente `GEMINI_API_KEY`:
   ```bash
   export GEMINI_API_KEY="sua-chave-do-gemini"
   ```

2. Crie e ative um ambiente virtual (opcional, mas recomendado):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Executando o Simulador

Execute o script `squad.py`:
```bash
python squad.py
```

### Exemplo de Uso

Ao iniciar o programa, você falará como o **Fundador** da empresa. Experimente apresentar um problema complexo:

*   *"Estamos sofrendo com atrasos nas entregas do time de desenvolvimento, e nossa infraestrutura está apresentando gargalos de escala. Além disso, precisamos decidir se usamos IA para automatizar nosso atendimento ao cliente. Como a squad pode resolver isso?"*

O **CEO** identificará quais executivos envolver (neste caso, o **CTO** para arquitetura/entregas, o **COO** para processos do time e o **CAIO** para a automação por IA), iniciará esses subagentes com instruções focadas, coletará os retornos e gerará um relatório estratégico completo e direcionado para você.
