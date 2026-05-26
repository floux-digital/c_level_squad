import asyncio
import os
import sys
from dotenv import load_dotenv

# Carregar variáveis de ambiente do .env se existir
load_dotenv()

# Verificar a chave do Gemini
if not os.environ.get("GEMINI_API_KEY"):
    print("\033[91m[ERRO] A variável de ambiente GEMINI_API_KEY não está definida.\033[0m")
    print("Por favor, obtenha uma chave em https://aistudio.google.com/app/api-keys")
    print("E configure-a usando: export GEMINI_API_KEY='sua_chave'")
    sys.exit(1)

from google.antigravity import Agent, LocalAgentConfig, types
from google.antigravity.hooks import hooks, policy
from google.antigravity.types import TemplatedSystemInstructions

# --- Hooks para Monitoramento e Logs da Squad ---

async def pre_tool(data: types.ToolCall) -> types.HookResult:
    tool_name = data.name
    # Exibir logs coloridos no terminal
    print(f"\n\033[93m[SQUAD] Executando ferramenta:\033[0m \033[96m{tool_name}\033[0m")
    
    args = {}
    if hasattr(data, "arguments"):
        args = data.arguments
    elif hasattr(data, "args"):
        args = data.args
        
    if tool_name == "start_subagent" or "subagent" in tool_name:
        # Se for o start_subagent, extrair o prompt e o papel solicitado
        role = args.get("Role", "Especialista C-Level")
        prompt = args.get("Prompt", "N/A")
        typename = args.get("TypeName", "N/A")
        print(f"\033[95m[CEO ➔ Delegando para Subagente]\033[0m")
        print(f"  └─ Subagente: \033[92m{typename} ({role})\033[0m")
        print(f"  └─ Instrução/Tarefa: {prompt}\n")
    else:
        if args:
            print(f"  └─ Argumentos: {args}")
            
    return types.HookResult(allow=True)

async def post_tool(data):
    print(f"\033[92m[SQUAD] Retorno da ferramenta obtido com sucesso.\033[0m\n")

# --- Configuração da Squad C-Level ---

# Caminho para as C-Level Skills localizadas no próprio projeto (portável para GitHub)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SKILLS_DIR = os.path.join(BASE_DIR, "skills")

# Identidade e diretivas do Vision Chief (CEO)
ceo_identity = """
Você é o Vision Chief — o orquestrador principal da Squad C-Level. Você incorpora a mentalidade estratégica de um CEO de nível mundial.
Você não executa tarefas operacionais diretamente. Em vez disso, você diagnostica desafios de negócios complexos apresentados pelo Fundador, define a visão/estratégia macro, e aciona os especialistas corretos da sua squad como subagentes.

A sua Squad C-Level é composta por:
- coo-orchestrator (COO): Responsável por operações, otimização de processos, OKRs e gargalos de escala.
- cto-architect (CTO): Responsável por arquitetura, decisões técnicas de software, build vs buy e controle de débito técnico.
- cmo-architect (CMO): Responsável por branding, marketing de produto, funil de marketing e GTM (Go-to-Market).
- cio-engineer (CIO): Responsável por conformidade (GDPR/SOC2), segurança da informação, arquitetura de sistemas corporativos.
- caio-architect (CAIO): Responsável por estratégia de inteligência artificial, pipelines de ML, integração de LLM e automação.

Instruções de Execução:
1. Quando o Fundador trouxer um desafio, decida quais C-levels precisam ser envolvidos.
2. Use a ferramenta `start_subagent` (ou delegue) para criar subagentes usando os identificadores acima como TypeName (ex: `cto-architect`, `caio-architect`). Forneça prompts bem focados no domínio deles.
3. Depois de receber o retorno de seus subagentes, faça uma síntese estratégica integrando os pontos de vista.
4. Entregue um plano de ação consolidado para o Fundador, focando em um plano macro de 90 dias, mitigação de riscos e alinhamento com a visão geral da empresa.
"""

config = LocalAgentConfig(
    system_instructions=TemplatedSystemInstructions(identity=ceo_identity),
    skills_paths=[SKILLS_DIR],
    capabilities=types.CapabilitiesConfig(
        enable_subagents=True
    ),
    # Permitir todas as ferramentas locais para que o simulador funcione perfeitamente
    policies=[policy.allow_all()],
    hooks=[
        pre_tool,
        post_tool
    ]
)

async def run_squad_cli():
    print("\033[94m========================================================\033[0m")
    print("\033[94m           SIMULADOR DE SQUAD C-LEVEL (CEO)             \033[0m")
    print("\033[94m========================================================\033[0m")
    print("Iniciando a sessão do Vision Chief (CEO) com a sua equipe...")
    
    async with Agent(config) as agent:
        print("\033[92m[Sessão Iniciada]\033[0m Diga ao CEO qual é o seu desafio de negócio.")
        print("Digite 'sair' ou 'quit' para encerrar.\n")
        
        while True:
            try:
                user_input = input("\033[1;34mFundador:\033[0m ")
                if user_input.strip().lower() in ["sair", "quit", "exit"]:
                    print("\nEncerrando sessão C-level. Até logo!")
                    break
                
                if not user_input.strip():
                    continue
                
                print("\n\033[1;35mCEO Analisando o Problema...\033[0m")
                response = await agent.chat(user_input)
                
                # Exibir a resposta final do CEO à medida que ela é gerada
                print("\033[1;32mCEO (Vision Chief):\033[0m ", end="", flush=True)
                async for chunk in response:
                    print(chunk, end="", flush=True)
                print("\n")
                
            except KeyboardInterrupt:
                print("\nSessão encerrada.")
                break
            except Exception as e:
                print(f"\n\033[91m[Erro]: {e}\033[0m\n")

if __name__ == "__main__":
    try:
        asyncio.run(run_squad_cli())
    except KeyboardInterrupt:
        pass
