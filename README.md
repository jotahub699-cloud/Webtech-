# WebTech

**Network Security & Maintenance**  
Versão inicial: `1.0.0`  
Plataformas: Termux (Android) e Linux  
Linguagem: Python 3

O WebTech é uma ferramenta de terminal para diagnóstico básico de conectividade e manutenção dos próprios arquivos locais do aplicativo.

## Funcionalidades da versão 1.0

- Identificação do IP local e tentativa de identificação do gateway padrão.
- Teste de conectividade com o gateway usando `ping`, quando disponível.
- Verificação de resolução DNS.
- Verificação de acesso HTTPS à internet.
- Log Manager: visualizar e exportar registros do próprio WebTech.
- Cache Cleaner: limpar somente o cache pertencente ao WebTech.
- Compatibilidade inicial com Termux e distribuições Linux.

## Requisitos

- Python 3.9 ou superior (recomendado).
- Termux atualizado ou Linux.
- Conexão de rede para os testes DNS/HTTPS.

## Instalação no Termux

Instale o Termux por uma fonte confiável e abra o terminal:

```bash
pkg update && pkg upgrade -y
pkg install python git iputils -y
git clone https://github.com/jotahub699-cloud/WebTech.git
cd WebTech
python main.py
```

Substitua `SEU-USUARIO` pelo seu nome de usuário do GitHub e ajuste o endereço do repositório, se necessário.

Para executar apenas o diagnóstico:

```bash
python main.py --diagnose
```

## Instalação no Linux

```bash
sudo apt update
sudo apt install python3 git iputils-ping -y
git clone https://github.com/jotahub699-cloud/WebTech.git
cd WebTech
python3 main.py
```

## Onde ficam os dados?

O WebTech cria seus próprios arquivos em:

```text
~/.webtech/
├── logs/
├── cache/
└── exports/
```

Os logs e o cache gerenciados pelo programa pertencem exclusivamente ao WebTech.

## Limitações importantes

- A versão 1.0 não faz login no painel do roteador nem modifica suas configurações.
- Não apaga histórico de navegação, logs do roteador ou registros mantidos pela operadora.
- O acesso a informações Wi-Fi e a dispositivos conectados pode ser limitado pelo Android, pelo fabricante e pelas permissões disponíveis.
- O resultado de `ping` pode ser bloqueado pelo roteador ou pela rede; ausência de resposta não prova que o roteador esteja desligado.
- Compatibilidade com fabricantes exige adaptadores específicos, documentação e testes por modelo/firmware. Ela não é universal nesta versão.

## Segurança

Use o WebTech somente em dispositivos e redes próprios ou com autorização explícita. O programa não tenta contornar autenticação nem alterar controles de segurança.

## Próximas versões

- Adaptadores documentados para APIs oficiais de fabricantes.
- Inventário de dispositivos com métodos compatíveis com o ambiente.
- Relatórios exportáveis.
- Backup e auditoria de configurações, com autorização e confirmação.
- Interface gráfica opcional para Linux.

## Licença

Este projeto está disponibilizado sob a licença MIT. Consulte `LICENSE`. (por favor não use ainda está em Beta)
