# Correlation Scraper: JSON & HTML String Matcher

Este script em Python foi desenvolvido para auxiliar em processos de investigação digital e análise de dados. Ele realiza a extração de tokens de um arquivo JSON estruturado e os correlaciona com o conteúdo de um arquivo HTML, identificando padrões comuns e mapeando suas ocorrências exatas no código-fonte.

## 📌 Objetivo

O objetivo principal é identificar a persistência ou o vazamento de strings (tokens, IDs, usernames, chaves ou variáveis) entre dados brutos (JSON) e a interface final apresentada ao usuário (HTML). É uma ferramenta útil para:
* **Investigação OSINT:** Cruzamento de dados de APIs com páginas web.
* **Digital Forensics:** Identificação de rastros de dados em arquivos de cache ou indexação local.
* **Pentesting/Bug Bounty:** Verificação de como dados de back-end estão sendo refletidos no front-end.

## 🚀 Funcionalidades

* **Interface de Linha de Comando (CLI):** Utiliza argumentos padronizados para facilitar o uso via terminal.
* **Extração Recursiva:** Percorre objetos JSON complexos (dicionários e listas) para extrair todas as strings.
* **Filtragem por Regex:** Utiliza a expressão regular `[a-zA-Z0-9_\-]{4,}` para capturar apenas tokens relevantes (mínimo de 4 caracteres, ignorando caracteres especiais simples).
* **Relatório Detalhado:** Gera um arquivo `correlation_report.txt` contendo:
    * Total de strings correlacionadas.
    * A listagem das strings comuns.
    * O número da linha e o conteúdo exato onde a string foi encontrada no arquivo HTML.

## 🛠️ Requisitos

* Python 3.x

## 📂 Como Usar

1.  **Pré-requisitos:** Certifique-se de ter o Python 3.x instalado em sua máquina.
2.  **Execução:**
    ```bash
    python correlations.py -j <caminho_do_arquivo_json> -w <caminho_do_arquivo_html> -o(opcional) <caminho_do_arquivo_saida>
    ```
3.  **Interação:** Você deverá executar o script passando os caminhos dos arquivos como argumentos.
    * **-j ou --json:** Digite o caminho relativo ou absoluto (ex: `./dados/extraido.json`).
    * **-w ou --web:** Digite o caminho relativo ou absoluto (ex: `./index.html`).
    * **-o ou --output: (Opcional)** Digite o caminho e nome do arquivo de destino (ex: `./relatorio.txt`).
4.  **Resultado:** Caso não informado o caminho do arquivo de saída, o terminal exibirá o total de strings encontradas e o script criará o arquivo `correlation_report.txt` no diretório atual.

## 📄 Exemplo de Saída no Relatório

```text
[+] Strings correlacionadas: 2

=== session_id_99 ===
Linha 15: <meta name="session" content="session_id_99">
Linha 204: var currentSession = "session_id_99";

=== user_tag ===
Linha 50: <span class="profile">user_tag</span>
```

## ⚖️ Licença

Distribuído sob a licença Apache. Veja `LICENSE` para mais informações.


