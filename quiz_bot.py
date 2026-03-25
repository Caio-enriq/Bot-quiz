import os
import sys
import subprocess
import locale

def get_sys_lang():
    """Detect the OS language / Detecta o idioma do SO."""
    try:
        lang, _ = locale.getlocale()
        if not lang:
            import ctypes
            windll = ctypes.windll.kernel32
            lang = locale.windows_locale.get(windll.GetUserDefaultUILanguage())
        if lang and 'pt' in lang.lower():
            return 'pt'
    except:
        pass
    return 'en'

LANG = get_sys_lang()

i18n = {
    'pt': {
        'req_setup': "🔧 Configuração Inicial de Dependências Necessária",
        'missing_libs': "Bibliotecas ausentes",
        'installing': "Instalando pacotes automaticamente. Isso pode levar alguns minutos...",
        'install_success': "✅ Instalação concluída com sucesso!",
        'restart_msg': "🚀 TUDO PRONTO! Por favor, FECHE ESTA JANELA e inicie o programa novamente.",
        'press_enter': "Pressione ENTER para fechar...",
        'install_error': "❌ Erro ao instalar dependências:",
        
        'api_missing': "API Key do Gemini não encontrada ou é inválida!",
        'api_instructions': "Por favor, defina a variável de ambiente [yellow]GEMINI_API_KEY[/yellow] ou edite o arquivo [yellow].env[/yellow].",
        'error_config': "Erro de Configuração",
        'init_ai': "Inicializando circuitos neurológicos (IA)...",
        'ai_online': "✓ Inteligência Artificial configurada e online!",
        'ai_fail': "Falha ao conectar à API da IA:",
        'net_error': "Erro de Rede",
        
        'scanning': "📸 Escaneando a tela atual...",
        'analyzing': "🤖 Analisando a imagem em busca da resposta correta...",
        'no_response': "Nenhuma resposta retornada pela IA.",
        'api_error': "❌ Erro na interação com a API do Gemini:",
        
        'answer_found': "✅ RESPOSTA ENCONTRADA",
        'no_answer': "❌ Não foi possível determinar a resposta. Tente novamente.",
        'ready_next': "Pronto para a próxima questão. Pressione '{keys}' novamente.",
        'unexpected_error': "❌ Um erro inesperado ocorreu:",
        
        'bot_started': "🚀 QUIZ BOT PRO - INICIADO 🚀",
        'cmd_solve': "Pressione [bold yellow]{keys}[/bold yellow] para resolver a questão visível na tela.",
        'cmd_exit': "Pressione [bold yellow]{keys}[/bold yellow] a qualquer momento para encerrar o robô.",
        'cmd_table': "Tabela de Comandos",
        
        'closing': "Encerrando conexões. Até logo!",
        'interrupted': "Bot interrompido manualmente pelo usuário.",
        'kb_error': "Erro fatal na leitura do teclado:",
        'sys_fail': "FALHA CRÍTICA DO SISTEMA:",
        'fatal_error': "ERRO FATAL"
    },
    'en': {
        'req_setup': "🔧 Initial Dependency Setup Required",
        'missing_libs': "Missing libraries",
        'installing': "Installing packages automatically. This may take a few minutes...",
        'install_success': "✅ Installation completed successfully!",
        'restart_msg': "🚀 ALL SET! Please CLOSE THIS WINDOW and start the program again.",
        'press_enter': "Press ENTER to close...",
        'install_error': "❌ Error installing dependencies:",
        
        'api_missing': "Gemini API Key not found or invalid!",
        'api_instructions': "Please set the [yellow]GEMINI_API_KEY[/yellow] environment variable or edit the [yellow].env[/yellow] file.",
        'error_config': "Configuration Error",
        'init_ai': "Initializing AI neural circuits...",
        'ai_online': "✓ Artificial Intelligence configured and online!",
        'ai_fail': "Failed to connect to AI API:",
        'net_error': "Network Error",
        
        'scanning': "📸 Scanning current screen...",
        'analyzing': "🤖 Analyzing image for the correct answer...",
        'no_response': "No response returned by AI.",
        'api_error': "❌ Error interacting with Gemini API:",
        
        'answer_found': "✅ ANSWER FOUND",
        'no_answer': "❌ Could not determine the answer. Try again.",
        'ready_next': "Ready for next question. Press '{keys}' again.",
        'unexpected_error': "❌ An unexpected error occurred:",
        
        'bot_started': "🚀 QUIZ BOT PRO - STARTED 🚀",
        'cmd_solve': "Press [bold yellow]{keys}[/bold yellow] to solve the question visible on screen.",
        'cmd_exit': "Press [bold yellow]{keys}[/bold yellow] at any time to close the bot.",
        'cmd_table': "Command Table",
        
        'closing': "Closing connections. Goodbye!",
        'interrupted': "Bot manually interrupted by user.",
        'kb_error': "Fatal error reading keyboard:",
        'sys_fail': "CRITICAL SYSTEM FAILURE:",
        'fatal_error': "FATAL ERROR"
    }
}

t = i18n[LANG]

def install_dependencies():
    """Verifica e instala as bibliotecas necessárias automaticamente."""
    required_packages = ["pyautogui", "pillow", "google-generativeai", "keyboard", "rich", "python-dotenv"]
    
    missing_packages = []
    
    try: import pyautogui
    except ImportError: missing_packages.append("pyautogui")
    try: import google.generativeai
    except ImportError: missing_packages.append("google-generativeai")
    try: import keyboard
    except ImportError: missing_packages.append("keyboard")
    try: import rich
    except ImportError: missing_packages.append("rich")
    try: import dotenv
    except ImportError: missing_packages.append("python-dotenv")

    if missing_packages:
        print("=" * 50)
        print(t['req_setup'])
        print("=" * 50)
        print(f"{t['missing_libs']}: {', '.join(missing_packages)}")
        print(f"\n{t['installing']}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install"] + required_packages)
            print(f"\n{t['install_success']}")
            print(t['restart_msg'])
            input(f"\n{t['press_enter']}")
            sys.exit(0)
        except Exception as e:
            print(f"\n{t['install_error']} {e}")
            input(f"\n{t['press_enter']}")
            sys.exit(1)

# Runs dependency check
install_dependencies()

# Imports after required libs are verified
import keyboard
import pyautogui
import google.generativeai as genai
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
from rich.status import Status
from dotenv import load_dotenv

# Ignore deprecation warnings warnings / Ignora avisos
import warnings
warnings.filterwarnings("ignore")

console = Console()

class QuizBot:
    """Uma classe profissional para gerenciar o Robô de Quiz automatizado."""
    
    def __init__(self):
        self.hotkey = 'ctrl+alt+q'
        self.exit_key = 'esc'
        self.api_key = None
        self.model = None

    def setup_env(self):
        """Carrega variáveis de ambiente e valida a chave de API."""
        load_dotenv()
        
        self.api_key = os.environ.get("GEMINI_API_KEY", "AIzaSyDkf51AM6NJHF102VDFaUDuCHxE_wuHG-g")
        
        if not self.api_key or self.api_key == "COLOQUE_SUA_CHAVE_AQUI":
            console.print(Panel(
                f"[bold red]{t['api_missing']}[/bold red]\n{t['api_instructions']}", 
                title=t['error_config'], 
                style="red"
            ))
            input(f"\n{t['press_enter']}")
            sys.exit(1)

    def setup_ai(self):
        """Configura a inteligência artificial do Google Gemini."""
        try:
            with console.status(f"[bold green]{t['init_ai']}[/bold green]"):
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-2.5-flash')
                _ = self.model.generate_content("Diga OK") 
            console.print(f"[bold green]{t['ai_online']}[/bold green]")
        except Exception as e:
            console.print(Panel(f"[bold red]{t['ai_fail']}[/bold red] {e}", title=t['net_error'], style="red"))
            input(f"\n{t['press_enter']}")
            sys.exit(1)

    def get_correct_answer(self) -> str:
        """Captura a tela, envia para a IA e retorna a resposta."""
        console.print(f"\n[bold cyan]{t['scanning']}[/bold cyan]")
        screenshot = pyautogui.screenshot()
        
        prompt = """
        This is a screenshot of a multiple-choice quiz. 
        Please read the question and all the available options carefully. 
        Identify the correct answer.
        Output ONLY the EXACT TEXT of the correct option as it appears on the screen, without any extra commentary or punctuation around it.
        """
        
        console.print(f"[bold yellow]{t['analyzing']}[/bold yellow]")
        try:
            response = self.model.generate_content([screenshot, prompt])
            if response and response.text:
                return response.text.strip()
            return t['no_response']
        except Exception as e:
            console.print(f"[bold red]{t['api_error']}[/bold red] {e}")
            return None

    def on_hotkey(self):
        """Handler acionado quando o usuário aperta o atalho de teclado."""
        try:
            answer = self.get_correct_answer()
            if answer:
                panel = Panel(
                    f"[bold white]{answer.upper()}[/bold white]", 
                    title=t['answer_found'], 
                    border_style="green", 
                    expand=False,
                    padding=(1, 4)
                )
                console.print(panel)
            else:
                console.print(f"[bold red]{t['no_answer']}[/bold red]")
                
            console.print(f"[dim]{t['ready_next'].format(keys=self.hotkey.upper())}[/dim]")
        except Exception as e:
            console.print(f"[bold red]{t['unexpected_error']}[/bold red] {e}")

    def run(self):
        """Método principal que mantém o bot rodando e aguardando comandos."""
        console.clear()
        header = Text(t['bot_started'], justify="center", style="bold white on blue")
        console.print(Panel(header, border_style="blue", expand=False))
        
        self.setup_env()
        self.setup_ai()
        
        solve_msg = t['cmd_solve'].format(keys=self.hotkey.upper())
        exit_msg = t['cmd_exit'].format(keys=self.exit_key.upper())
        commands_text = f"  [green]▶[/green] {solve_msg}\n  [red]⏹[/red] {exit_msg}"
        
        console.print(Panel(commands_text, title=t['cmd_table'], border_style="cyan", expand=False))
        
        keyboard.add_hotkey(self.hotkey, self.on_hotkey)
        
        try:
            keyboard.wait(self.exit_key)
            console.print(f"\n[bold red]{t['closing']}[/bold red]")
        except KeyboardInterrupt:
            console.print(f"\n[bold red]{t['interrupted']}[/bold red]")
        except Exception as e:
            console.print(f"\n[bold red]{t['kb_error']}[/bold red] {e}")

if __name__ == "__main__":
    try:
        app = QuizBot()
        app.run()
    except Exception as e:
        import traceback
        if 'console' in globals():
            console.print(Panel(f"[bold red]{t['sys_fail']}[/bold red]\n{traceback.format_exc()}", title=t['fatal_error'], border_style="red"))
        else:
            print(f"CRITICAL ERROR:\n{traceback.format_exc()}")
        input("\nPress ENTER to close...")
