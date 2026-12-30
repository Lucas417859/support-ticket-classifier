"""Gera dataset FICTÍCIO reprodutível (seed fixa). Nenhum dado real de empresa."""
import csv, random
from pathlib import Path
SEED=42
# Templates variados por categoria; combinações geram frases distintas.
TEMPLATES={
 "acesso_senha":[
  "não consigo acessar o sistema com minha senha","esqueci minha senha e preciso redefinir o acesso",
  "minha conta foi bloqueada após várias tentativas de login","o login retorna usuário ou senha inválidos",
  "preciso liberar acesso ao portal para o novo colaborador","a autenticação em duas etapas não aceita o código",
  "minha senha expirou e não consigo trocar","não recebi o e-mail para redefinir a senha",
  "o acesso à pasta compartilhada foi negado","preciso de permissão para acessar o relatório financeiro",
  "o sistema pede troca de senha toda semana","meu usuário foi desativado e não consigo entrar"],
 "hardware":[
  "o computador não liga ao apertar o botão","a tela do notebook está piscando e com listras",
  "o teclado parou de funcionar algumas teclas","o mouse sem fio não responde mesmo com pilha nova",
  "o notebook está superaquecendo e desligando sozinho","a bateria do notebook não carrega mais",
  "o monitor externo não é reconhecido pelo computador","o computador faz um barulho estranho no ventilador",
  "preciso trocar o headset quebrado da estação","o disco do computador está com erro de leitura",
  "a webcam não é detectada nas reuniões","o computador trava ao abrir vários programas"],
 "rede":[
  "a internet caiu no setor inteiro","o wifi desconecta toda hora na sala de reunião",
  "não consigo acessar a rede interna pelo cabo","a conexão está muito lenta para abrir arquivos",
  "a vpn não conecta quando trabalho de casa","o site interno não carrega mas outros abrem",
  "perdi conexão com o servidor de arquivos","o ponto de rede da minha mesa não funciona",
  "a rede cai sempre no período da tarde","preciso de acesso wifi para um visitante",
  "o compartilhamento de rede não aparece no explorador","a ligação por voip fica cortando por causa da rede"],
 "software":[
  "o excel fecha sozinho ao abrir a planilha grande","preciso instalar o programa de leitura de pdf",
  "o sistema interno apresenta erro ao salvar o cadastro","a atualização do aplicativo travou na metade",
  "o outlook não sincroniza os e-mails novos","preciso atualizar a versão do navegador corporativo",
  "o programa de ponto não abre depois da atualização","a licença do software expirou e pede ativação",
  "o aplicativo apresenta tela branca ao iniciar","preciso instalar a ferramenta de videoconferência",
  "o sistema gera relatório com dados duplicados","o antivírus bloqueou um programa legítimo de trabalho"],
 "impressora":[
  "a impressora do setor está com papel atolado","não consigo imprimir nenhum documento na impressora",
  "a impressão sai borrada e com falhas","preciso trocar o toner da impressora do segundo andar",
  "a impressora não aparece na lista do computador","a fila de impressão está travada com vários documentos",
  "a impressora imprime só em preto e branco","o scanner da multifuncional não digitaliza",
  "a impressora apresenta erro de bandeja vazia","preciso instalar a impressora nova no meu computador",
  "a impressão frente e verso não funciona","a impressora faz barulho e não puxa o papel"],
}

# Exemplos "difíceis": vocabulário compartilhado entre categorias (ex.: acessar,
# sistema, não funciona) para a avaliação não ficar trivial.
DIFICEIS={
 "acesso_senha":["não consigo entrar no computador porque a senha não é aceita","o sistema bloqueou meu usuário depois da troca de senha","preciso acessar o sistema mas meu login foi suspenso","a tela de login não aceita minhas credenciais","esqueci a senha do e-mail corporativo","meu acesso ao sistema de ponto foi revogado","não consigo autenticar na rede com meu usuário","a senha do wifi de visitante não funciona para meu login","preciso resetar a senha do notebook","o programa pede senha mas não reconhece a minha","minha conta de rede está bloqueada","não tenho permissão para abrir o sistema financeiro","o acesso remoto pede credenciais que não tenho","troquei a senha e agora nada abre","o login no aplicativo falha com erro de autenticação"],
 "hardware":["o sistema fica lento porque o computador está com pouca memória","a tela congela e preciso reiniciar a máquina","o notebook não reconhece o cabo de rede conectado","o computador desliga quando abro o sistema pesado","a impressora local não responde porque a porta usb quebrou","o teclado digita caracteres errados no sistema","preciso trocar a fonte do computador que queimou","o monitor apaga quando mexo no cabo","a máquina faz barulho e trava na inicialização","o mouse para de funcionar no meio do trabalho","a bateria do notebook dura só vinte minutos","o computador não detecta o pendrive","preciso de um segundo monitor para minha estação","o fone não funciona em nenhuma porta do computador","a webcam do notebook está com imagem escura"],
 "rede":["não consigo acessar o sistema porque a conexão caiu","o programa não abre por falta de conexão com o servidor","a impressora de rede sumiu para todo o setor","o e-mail não envia por problema de conexão","a internet do notebook está instável no wifi","não consigo abrir arquivos da rede compartilhada","o sistema fica lento só quando estou na vpn","a conexão com a impressora de rede falhou","o site da empresa não abre na rede interna","perdi acesso à internet depois da mudança de sala","o wifi pede senha mas não conecta de jeito nenhum","a rede do andar caiu e ninguém acessa o servidor","a videochamada trava por causa da conexão","preciso liberar um site bloqueado na rede","o cabo de rede está conectado mas sem internet"],
 "software":["não consigo acessar o programa depois da atualização","o sistema de chamados apresenta erro ao anexar arquivo","preciso instalar o aplicativo no notebook novo","o programa de planilhas trava ao salvar na rede","a impressora não imprime por erro do driver instalado","o navegador fecha ao abrir o sistema interno","preciso atualizar o software de antivírus da máquina","o aplicativo de e-mail não abre anexos em pdf","o sistema pede licença mesmo já ativado","a ferramenta de reuniões não compartilha a tela","o programa apresenta erro de banco de dados ao consultar","preciso remover um software que não uso mais","a atualização do sistema operacional falhou","o leitor de pdf não abre documentos assinados","o aplicativo fica em tela branca após o login"],
 "impressora":["não consigo imprimir do sistema para a impressora do setor","a impressão do relatório sai cortada na margem","preciso imprimir mas a impressora está offline na rede","o documento fica na fila e nunca imprime","a multifuncional não copia nem digitaliza","a impressão colorida sai com cores trocadas","preciso configurar a impressora padrão no computador","a impressora imprime páginas em branco","o toner novo não foi reconhecido pela impressora","a bandeja de papel não fecha direito","preciso imprimir etiquetas mas a impressora não aceita o papel","a digitalização sai torta e ilegível","a impressora demora muito para imprimir uma página","o scanner não envia o arquivo para meu e-mail","a impressora do setor parou no meio da impressão"],
}

PREFIXOS=["","Olá, ","Bom dia, ","Por favor, ","Urgente: ","Desde ontem, ","Novamente, "]
SUFIXOS=["",". Podem ajudar?",". Obrigado.",". Isso está atrasando meu trabalho.",". Já reiniciei e continua.",". Acontece toda semana."]
def generate(n_per_class=50, seed=SEED):
    rng=random.Random(seed); rows=[]
    for cat,temps in TEMPLATES.items():
        combos=[f"{pre}{t}{suf}" for pre in PREFIXOS for t in temps for suf in SUFIXOS]
        rng.shuffle(combos)
        n_easy=max(0,n_per_class-len(DIFICEIS[cat]))
        textos=combos[:n_easy]+[f"{rng.choice(PREFIXOS)}{t}{rng.choice(SUFIXOS)}" for t in DIFICEIS[cat]][:n_per_class-n_easy]
        for text in textos:
            rows.append({"texto":text.strip(),"categoria":cat})
    rng.shuffle(rows); return rows
def main(out="data/tickets.csv"):
    rows=generate(); path=Path(out); path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        wr=csv.DictWriter(f,fieldnames=["texto","categoria"]); wr.writeheader(); wr.writerows(rows)
    print(f"Gerados {len(rows)} chamados fictícios em {path}")
if __name__=="__main__":
    import sys; main(sys.argv[1] if len(sys.argv)>1 else "data/tickets.csv")
