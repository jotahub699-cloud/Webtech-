import argparse
import os
import platform
import shutil
import socket
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

from .storage import APP_DIR, LOG_DIR, CACHE_DIR, log_event, export_logs, clear_app_cache

APP_NAME = "WebTech"


def print_header():
    print("\n" + "=" * 48)
    print("  WebTech - Network Security & Maintenance")
    print("  Versão 1.0.0 | Termux / Linux")
    print("=" * 48)


def get_default_gateway():
    # Linux e Android/Termux: lê a tabela de rotas IPv4, sem alterar a rede.
    route_file = Path("/proc/net/route")
    try:
        lines = route_file.read_text().splitlines()[1:]
        for line in lines:
            fields = line.split()
            if len(fields) > 2 and fields[1] == "00000000":
                gateway_hex = fields[2]
                raw = bytes.fromhex(gateway_hex)
                return socket.inet_ntoa(raw[::-1])
    except (OSError, ValueError, IndexError):
        pass
    return None


def get_local_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Não envia pacote; seleciona a interface usada para alcançar um IP externo.
        sock.connect(("1.1.1.1", 80))
        return sock.getsockname()[0]
    except OSError:
        return "Indisponível"
    finally:
        sock.close()


def check_ping(host):
    ping = shutil.which("ping")
    if not ping:
        return None, "Comando ping não encontrado."
    command = [ping, "-c", "1", "-W", "2", host]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=4)
        return result.returncode == 0, "Resposta recebida." if result.returncode == 0 else "Sem resposta."
    except (subprocess.TimeoutExpired, OSError) as exc:
        return False, str(exc)


def check_dns():
    try:
        address = socket.gethostbyname("example.com")
        return True, address
    except socket.gaierror as exc:
        return False, str(exc)


def check_internet():
    request = urllib.request.Request(
        "https://www.example.com/",
        headers={"User-Agent": "WebTech/1.0"}
    )
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            return response.status < 400, f"HTTP {response.status}"
    except Exception as exc:
        return False, str(exc)


def show_system():
    print("\n[ Sistema ]")
    print(f"Sistema: {platform.system()} {platform.release()}")
    print(f"Python: {platform.python_version()}")
    print(f"Ambiente: {'Termux/Android' if 'ANDROID_ROOT' in os.environ else platform.platform()}")
    print(f"IP local: {get_local_ip()}")
    print(f"Gateway provável: {get_default_gateway() or 'Não identificado'}")


def run_diagnostics():
    print("\n[ Diagnóstico de rede ]")
    gateway = get_default_gateway()
    local_ip = get_local_ip()
    print(f"IP local: {local_ip}")
    print(f"Gateway: {gateway or 'Não identificado'}")

    if gateway:
        ok, detail = check_ping(gateway)
        status = "OK" if ok else ("FALHOU" if ok is False else "INDISPONÍVEL")
        print(f"Roteador (ping): {status} - {detail}")

    dns_ok, dns_detail = check_dns()
    print(f"DNS: {'OK' if dns_ok else 'FALHOU'} - {dns_detail}")

    internet_ok, internet_detail = check_internet()
    print(f"Internet: {'OK' if internet_ok else 'FALHOU'} - {internet_detail}")

    log_event("Diagnóstico de rede executado")
    print("\nDiagnóstico concluído. Resultados salvos no log local do WebTech.")


def logs_menu():
    print("\n[ Log Manager ]")
    print(f"Diretório: {LOG_DIR}")
    print("1. Mostrar log")
    print("2. Exportar log")
    print("3. Limpar log local do WebTech")
    choice = input("Escolha: ").strip()

    log_file = LOG_DIR / "webtech.log"
    if choice == "1":
        if log_file.exists():
            print(log_file.read_text(errors="replace"))
        else:
            print("Ainda não existem registros.")
    elif choice == "2":
        destination = export_logs()
        print(f"Log exportado para: {destination}")
    elif choice == "3":
        confirm = input("Apagar somente os logs criados pelo WebTech? (s/N): ").strip().lower()
        if confirm == "s":
            log_file.write_text("", encoding="utf-8")
            print("Logs locais do WebTech limpos.")
            log_event("Logs locais limpos pelo usuário")
        else:
            print("Operação cancelada.")
    else:
        print("Opção inválida.")


def cache_menu():
    print("\n[ Cache Cleaner ]")
    total = sum(p.stat().st_size for p in CACHE_DIR.rglob("*") if p.is_file())
    print(f"Cache próprio do WebTech: {total} bytes")
    confirm = input("Limpar somente o cache temporário do WebTech? (s/N): ").strip().lower()
    if confirm == "s":
        removed = clear_app_cache()
        print(f"Arquivos removidos: {removed}")
        log_event(f"Cache local do WebTech limpo: {removed} arquivo(s)")
    else:
        print("Operação cancelada.")


def show_safety_notice():
    print("\n[ Limites e segurança ]")
    print("- O WebTech realiza diagnósticos locais e não altera o roteador.")
    print("- A limpeza de logs remove apenas registros criados pelo próprio WebTech.")
    print("- O programa não apaga histórico de navegação mantido pelo roteador ou provedor.")
    print("- Só administre roteadores e redes que sejam seus ou para os quais tenha autorização.")


def main():
    parser = argparse.ArgumentParser(description="WebTech - diagnóstico de rede para Termux/Linux")
    parser.add_argument("--diagnose", action="store_true", help="Executa diagnóstico sem abrir o menu")
    args = parser.parse_args()

    print_header()
    if args.diagnose:
        run_diagnostics()
        return

    while True:
        print("\nMENU PRINCIPAL")
        print("1. Diagnóstico de rede")
        print("2. Informações do sistema")
        print("3. Log Manager")
        print("4. Cache Cleaner")
        print("5. Avisos e limites")
        print("0. Sair")
        choice = input("\nWebTech> ").strip()

        if choice == "1":
            run_diagnostics()
        elif choice == "2":
            show_system()
        elif choice == "3":
            logs_menu()
        elif choice == "4":
            cache_menu()
        elif choice == "5":
            show_safety_notice()
        elif choice == "0":
            print("WebTech encerrado.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
  
