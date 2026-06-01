# 🛡️ CyberWiFi Monitor

> Um centro de monitoramento de rede, segurança e conexões em tempo real desenvolvido em Python.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-green)
![License](https://img.shields.io/badge/License-MIT-orange)

---

## 📸 Preview

> Adicione aqui um print do aplicativo

```md
![CyberWiFi Monitor](images/dashboard.png)
```

Exemplo:

<p align="center">
  <img src="assets/screenshot.png" width="900">
</p>

---

## Sobre o Projeto

O **CyberWiFi Monitor** é uma ferramenta desenvolvida em Python para monitoramento de rede, análise de segurança e visualização de conexões em tempo real diretamente no terminal.

O objetivo do projeto é fornecer uma visão clara do estado da máquina, utilização da rede e possíveis comportamentos suspeitos através de uma interface moderna construída com a biblioteca **Rich**.

---

## Funcionalidades

### 🌐 Rede

* IP Local
* IP Público
* Gateway
* DNS
* Hostname
* Interfaces de rede
* Monitoramento de tráfego

### ⚡ Monitoramento em Tempo Real

* Upload atual
* Download atual
* Atualização automática
* Dashboard dinâmico

### 💻 Sistema

* Uso de CPU
* Uso de RAM
* Uso de Disco
* Informações do sistema operacional
* Data de inicialização

### 🔒 Segurança

* Status do Firewall
* Portas abertas
* Security Score
* Análise básica de risco

### 🌎 Conexões

* Processos conectados à internet
* PID do processo
* IP remoto
* Status da conexão

### 🚨 Alertas Inteligentes

* Muitas conexões simultâneas
* Processos incomuns
* Comportamentos potencialmente suspeitos

### 🌍 Geolocalização de IPs

* País
* Cidade
* ISP

---

## Interface

O projeto utiliza a biblioteca Rich para criar uma interface moderna diretamente no terminal.

Exemplo:

```text
╔════════════════════════════════════╗
║      CYBER WIFI MONITOR V3         ║
║      Network Security Center       ║
╚════════════════════════════════════╝

┌──────── Rede ────────┐
│ IP Local            │
│ IP Público          │
│ Gateway             │
└─────────────────────┘

┌────── Sistema ──────┐
│ CPU  12%            │
│ RAM  46%            │
│ SSD  58%            │
└─────────────────────┘

┌──── Segurança ──────┐
│ Firewall ON         │
│ Score 100/100       │
└─────────────────────┘

┌── Cyber Traffic ────┐
│ Upload   20 KB/s    │
│ Download 1.2 MB/s   │
└─────────────────────┘
```

---

## 🏗️ Estrutura do Projeto

```text
WiFiSecurity/

├── main.py
│
├── core/
│   ├── network.py
│   ├── network_monitor.py
│   ├── systeminfo.py
│   ├── security.py
│   ├── connections.py
│   ├── geolocation.py
│   └── threat_detector.py
│
└── ui/
    └── dashboard.py
```

---

## 📦 Instalação

Clone o repositório:

```bash
git clone https://github.com/RenanPBRBS/CyberWiFiMonitor
```

Entre na pasta:

```bash
cd CyberWiFiMonitor
```

Instale as dependências:

```bash
pip install rich
pip install psutil
pip install requests
```

Ou:

```bash
pip install rich psutil requests
```

---

## ▶️ Executando

```bash
python main.py
```

---

## 🛠️ Tecnologias Utilizadas

* Python
* Rich
* Psutil
* Requests

---

## 📈 Roadmap

### V1

* Dashboard básico
* Informações de rede
* Scanner inicial

### V2

* Sistema de monitoramento
* Conexões ativas
* Security Score

### V3

* Cyber Traffic
* Geolocalização
* Alertas de ameaça
* Interface Cyberpunk

### Futuras versões

* Exportação CSV
* Exportação JSON
* Histórico persistente
* Scanner de portas
* Dashboard Web
* Banco de dados
* Integração com GeoLite2
* Monitoramento remoto
* Notificações em tempo real

---

## 🎯 Objetivos de Aprendizado

Este projeto foi criado para praticar conceitos de:

* Programação em Python
* Redes de computadores
* Monitoramento de sistemas
* Segurança da informação
* Processamento de conexões TCP/IP
* Interfaces modernas em terminal

---

## 📄 Licença

Este projeto está sob a licença MIT.

---

## 👨‍💻 Autor

**Renan Candim**

* Engenharia de Software
* Python Developer
* Data Analytics Enthusiast

GitHub:
https://github.com/RenanPBRBS

LinkedIn:
https://linkedin.com/in/renan-candim

---

⭐ Se este projeto foi útil para você, considere deixar uma estrela no repositório.
