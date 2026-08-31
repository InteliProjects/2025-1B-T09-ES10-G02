# Inteli - Instituto de Tecnologia e Liderança


# CI/CD Automation Framework


## 📜 Descrição

Antes do projeto, o fluxo de entrega da **Timenow** dependia de etapas manuais de build, teste e deploy. Isso gerava ambientes inconsistentes, alto risco de falhas em produção e dificuldade de padronização entre times de desenvolvimento. A proposta foi construir, num primeiro momento, um pipeline de **Integração Contínua (CI)** robusto e validado por testes automatizados, evoluindo depois para **Entrega Contínua (CD)** com deploys automatizados e rollback.

## 🎯 Objetivos

- Pipelines de CI/CD baseados em YAML no Azure Pipelines, disparados automaticamente a cada commit ou pull request nas branches develop e feature
- Builds containerizados com Docker, com push das imagens para um registry
- Versionamento automático via Git tags a cada release
- Proteção de branch e fluxo obrigatório de pull request, com aprovação mínima de um revisor antes do merge
- Execução automática de testes unitários e de integração a cada build, com publicação de relatórios de cobertura como artefato do pipeline
- Deploy automatizado em estágios (QAS → Produção), com rollback automático em caso de falha
- Análise estática de código com SonarQube e verificação de vulnerabilidades com Snyk, integradas diretamente ao pipeline de CI

## 📁 Arquitetura e stack técnica

| Camada | Ferramentas |
|---|---|
| Orquestração de pipeline | Azure Pipelines (YAML) |
| Qualidade de código local | Husky, lint-staged, ESLint, Commitizen |
| Análise estática | SonarQube |
| Análise de segurança | Snyk |
| Testes automatizados | Jest, PyTest |
| Build e empacotamento | Docker |
| Deploy e orquestração | Azure Kubernetes Service (AKS) |
| Segredos e configuração | Azure Key Vault |
| Observabilidade | Azure Monitor, Grafana |
| Catálogo de serviços | Backstage (integrado ao Azure DevOps, Kubernetes e Grafana) |

A arquitetura segue o modelo C4 para documentação, e o fluxo de deploy foi desenhado com estratégias de deployment slots para garantir zero downtime, com rollback automático caso a validação pós-deploy falhe.

## 🧩 Fluxo do pipeline

**CI (Integração Contínua):**
1. Commit ou abertura de pull request dispara o pipeline
2. Análise estática de código (SonarQube)
3. Varredura de segurança de dependências (Snyk)
4. Execução dos testes automatizados (unitários e de integração)
5. Build da aplicação e da imagem Docker

**CD (Entrega Contínua):**
1. Deploy automatizado no ambiente de QAS
2. Validação e aprovação
3. Deploy em produção via deployment slots, com rollback automático em caso de falha

## ✨ Qualidade de código e padronização

O projeto adota Git Flow como modelo de branching, com push direto bloqueado nas branches principais e revisão obrigatória via pull request. Hooks de pré-commit (Husky + lint-staged) garantem que apenas código formatado e sem erros de lint chegue ao repositório, e o Commitizen padroniza as mensagens de commit seguindo Conventional Commits.

## 🗂️ Catálogo de serviços (Backstage)

Como parte da governança do ecossistema DevOps, o projeto integrou o Backstage como hub central de serviços, reunindo em um único lugar: visibilidade dos pipelines do Azure DevOps, status de pods e workloads no Kubernetes, dashboards do Grafana e documentação técnica (via TechDocs), além de templates para criação padronizada de novos serviços.

## Equipe

Projeto desenvolvido em grupo (Grupo 04) no Inteli, em parceria com a Timenow Engenharia:

- Bruna Brasil
- Bianca Borges
- Kaiane Souza
- Rafael Coutinho
- Heitor Prudente
- Leandro Gomes

## 📋 Licença/License

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/2023M4T10Inteli/grupo3">Rappitors</a> by <a href="https://github.com/2023M3T10-Inteli">Inteli</a>, is licensed under <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>

