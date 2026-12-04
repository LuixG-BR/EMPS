# EMPS Mobile

**Epilepsy Monitoring and Prevention System (EMPS)**  
Sistema de Monitoramento e Prevenção da Epilepsia

Aplicativo mobile desenvolvido como parte do projeto de Trabalho de Conclusão de Curso (TCC), com o objetivo de oferecer aos pacientes uma interface para acompanhamento de informações relacionadas ao monitoramento cardíaco e à prevenção de crises epilépticas.

---

## 1. Sobre o projeto

O EMPS é um sistema desenvolvido para auxiliar no monitoramento de pacientes com epilepsia por meio de uma cinta cardíaca integrada a sensores de movimento.

O aplicativo mobile é responsável por apresentar informações ao paciente, receber dados do dispositivo de monitoramento e estabelecer comunicação com a API responsável pelo processamento e armazenamento das informações.

## 2. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| React Native | Desenvolvimento mobile |
| Expo | Ambiente de desenvolvimento e execução |
| JavaScript | Linguagem de programação |
| AsyncStorage | Armazenamento local de informações de autenticação |
| Axios | Comunicação com a API |
| Supabase | Banco de dados |
| Render | Hospedagem do backend |
| ESP32 | Microcontrolador do dispositivo |
| MPU6050 | Sensor de movimento e aceleração |
| Cinta cardíaca Bluetooth | Aquisição da frequência cardíaca |

## 3. Funcionalidades

O aplicativo possui as seguintes funcionalidades:

- **Autenticação:** login do paciente utilizando suas credenciais.
- **Monitoramento cardíaco:** acompanhamento das informações de frequência cardíaca.
- **Monitoramento em tempo real:** recebimento e apresentação dos dados coletados pelo dispositivo.
- **Medicamentos:** visualização dos medicamentos associados ao paciente.
- **Integração com a API:** comunicação com o backend para consulta e envio de informações.
- **Gerenciamento de sessão:** armazenamento do token de autenticação e possibilidade de logout.

## 4. Arquitetura e comunicação

O aplicativo faz parte de uma arquitetura integrada, na qual cada componente possui uma responsabilidade específica.

### Fluxo de funcionamento

1. A cinta cardíaca realiza a leitura da frequência cardíaca.
2. O ESP32 recebe e processa as informações dos sensores.
3. Os dados são encaminhados ao aplicativo mobile.
4. O aplicativo estabelece comunicação com a API.
5. O backend realiza o processamento, validação e armazenamento das informações.
6. Os dados ficam disponíveis para consulta e acompanhamento.

### Estrutura simplificada

```text
CINTA CARDÍACA + MPU6050
          |
          v
         ESP32
          |
          v
     APLICATIVO
    REACT NATIVE
          |
          v
       BACKEND
       FASTAPI
          |
          v
       SUPABASE
       DATABASE
```

## 5. Comunicação com o Backend

O aplicativo utiliza uma API REST desenvolvida em Python com FastAPI.

**URL da API:**

https://emps-backend-17ip.onrender.com

**Documentação da API:**

https://emps-backend-17ip.onrender.com/docs#/

A comunicação é realizada por requisições HTTP, utilizando autenticação baseada em JWT.

O aplicativo utiliza o token recebido durante o login para acessar os recursos protegidos da API.

## 6. Organização do projeto

A estrutura principal do aplicativo está organizada da seguinte maneira:

```text
mobile/
│
├── src/
│   ├── services/
│   │   └── api.js
│   │
│   ├── ...
│
├── assets/
│
├── App.js
├── app.json
├── package.json
└── README.md
```

**Principais responsabilidades:**

- `src/services/api.js`: configuração e comunicação com a API.
- `App.js`: inicialização e estrutura principal do aplicativo.
- `assets/`: armazenamento de imagens, ícones e outros recursos visuais.
- `app.json`: configurações do aplicativo Expo.
- `package.json`: dependências e scripts do projeto.

*Observação: a estrutura acima apresenta os principais arquivos conhecidos, podendo variar conforme a organização atual do repositório.*

## 7. Como executar o projeto

### Pré-requisitos

Antes de iniciar, é necessário possuir:

- Node.js instalado.
- npm instalado.
- Expo CLI / ferramentas do Expo.
- Aplicativo Expo Go ou emulador Android configurado.

### 1. Clonar o repositório

```bash
git clone https://github.com/LuixG-BR/TCC.git
```

### 2. Acessar a pasta mobile

```bash
cd TCC/mobile
```

*Ajuste o caminho caso a pasta do aplicativo esteja organizada em outro diretório.*

### 3. Instalar as dependências

```bash
npm install
```

### 4. Iniciar o aplicativo

```bash
npx expo start
```

Caso necessário, limpar o cache:

```bash
npx expo start --clear
```

Após a inicialização, utilize o QR Code para executar o aplicativo em um dispositivo compatível ou abra-o em um emulador.

## 8. Integração com o dispositivo

O projeto prevê a integração entre o aplicativo e um dispositivo físico baseado em ESP32, utilizando uma cinta cardíaca Bluetooth e o sensor MPU6050.

O objetivo dessa integração é permitir a aquisição de informações cardíacas e de movimento para alimentar o sistema de monitoramento.

A comunicação e o processamento dos dados devem respeitar a arquitetura definida para o dispositivo e o backend.

## 9. Objetivo do aplicativo

O EMPS Mobile busca proporcionar uma interface acessível para o acompanhamento do paciente, integrando informações coletadas pelo dispositivo físico aos serviços disponibilizados pelo backend.

O aplicativo faz parte de uma solução tecnológica de apoio ao monitoramento da epilepsia, não substituindo diagnóstico ou acompanhamento médico.

---

**Projeto desenvolvido como Trabalho de Conclusão de Curso (TCC).**

**EMPS — Epilepsy Monitoring and Prevention System.**