import json
import re
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(
        description="Analisa correlações de strings entre um arquivo JSON e um arquivo HTML."
    )
parser.add_argument("-j", "--json", required=True, help="Caminho para o arquivo JSON de origem.")
parser.add_argument("-w", "--web", required=True, help="Caminho para o arquivo HTML de destino.")
parser.add_argument("-o", "--output", default="correlation_report.txt", help="Nome do arquivo de relatório (padrão: correlation_report.txt).")

args = parser.parse_args()
json_file = Path(args.json)
html_file = Path(args.web)
relatorio_path = Path(args.output)

if not json_file.exists() or not html_file.exists():
    print("[!] Erro: Um ou ambos os arquivos de entrada não foram encontrados.")
    exit(1)

TOKEN_REGEX = re.compile(r"[a-zA-Z0-9_\-]{4,}")

def extract_strings_from_json(obj):
    strings = set()
    if isinstance(obj, dict):
        for v in obj.values():
            strings |= extract_strings_from_json(v)
    elif isinstance(obj, list):
        for i in obj:
            strings |= extract_strings_from_json(i)
    elif isinstance(obj, str):
        strings |= set(TOKEN_REGEX.findall(obj.lower()))
    return strings

with json_file.open(encoding="utf-8", errors="ignore") as f:
    json_data = json.load(f)

json_strings = extract_strings_from_json(json_data)

html_content = html_file.read_text(encoding="utf-8", errors="ignore").lower()
html_strings = set(TOKEN_REGEX.findall(html_content))

common_strings = sorted(json_strings & html_strings)

total_correlations = f"[+] Strings correlacionadas: {len(common_strings)}\n"
print(total_correlations)

with relatorio_path.open("w", encoding="utf-8") as report:
    report.write(total_correlations)
    for s in common_strings:
        if s in html_content:
            report.write(f"\n=== {s} ===\n")
            for i, line in enumerate(html_content.splitlines(), 1):
                if s in line:
                    report.write(f"Linha {i}: {line.strip()}\n")

print(f"\n[+] Relatório de correlações salvo em: {relatorio_path}")
