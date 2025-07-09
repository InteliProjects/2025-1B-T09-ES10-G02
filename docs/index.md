<table>
<tr>
<Table>
  <tr>
    <td><a href= "https://timenow.com.br/"><img src="images/timenow-logo.png" alt="Timenow" border="0"></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="images/inteli-logo.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
    </td>
  </tr>
</table>

# Grupo 04

## Desenvolvido por Grupo 04

## :student: Integrantes:

- <a href="https://www.linkedin.com/in//">Bruna Brasil</a>
- <a href="https://www.linkedin.com/in//">Bianca Borges</a>
- <a href="https://www.linkedin.com/in/kaiane-souza/">Kaiane Souza</a>
- <a href="https://www.linkedin.com/in//">Rafael Coutinho</a>
- <a href="https://www.linkedin.com/in//">Heitor Prudente</a>
- <a href="https://www.linkedin.com/in//">Leandro Gomes</a>

## Summary

- [1. Product Discovery](#1-product-discovery)
  -[1.1 Product Vision](#11-product-vision)
  -[1.2 Feature Brainstorming](#12-feature-brainstorming)
  -[1.3 Features ](#13-features)
  -[1.4 Feature Sequencing ](#14-feature-sequencing)
  -[1.5 Product Canvas](#15-product-canvas)
  -[1.6 Use Case](#16-use-case)
- [2. Requirements Gathering and Solution Architecture](#2-requirements-gathering-and-solution-architecture)
  -[2.1 Definition of personas ](#21-definition-of-personas)
  -[2.2 User Journey](#22-user-journey)
  -[2.3 User Stories](#23-user-stories)
  -[2.4 Functional Requirements](#24-functional-requirements)
  -[2.5 Non Functional Requirements](#25-non-functional-requirements)
  -[2.6 C4 Model](#26-c4-model)
  -[2.7 Contextualization of Architecture](#27-contextualization-of-architecture)
  -[2.8 Service Blueprint for CI/CD](#28-service-blueprint-for-cicd-pipeline-execution)
  -[2.9 Conclusion of Personas](#29-conclusion-of-personas-user-journey-and-service-blueprint)
- [3. Configuration Management](#3-configuration-management)
  -[3.1 Why using Config. Management?](#31-why-growing-systems-need-configuration-management)
  -[3.2 How to use Config. Management](#32-how-to-configuration-management-in-practice)
  -[3.3 Development Workflow Pattern](#33-development-workflow-pattern)
  -[3.4 Repositories Configuration](#34-repositories-configuration)
- [4. Defining metrics](#4-defining-metrics)
- [5. Static Code Analysis](#5-static-code-analysis-configuration)
  -[5.1 Repositories Configuration](#51-overview-of-implemented-tools)
  -[5.2 Husky](#52-husky--git-hook-automation)
  -[5.3 ESlint](#53-lint-staged--targeted-code-quality-checks)
  -[5.4 Commitizen](#54-commitizen--standardizing-commit-messages)
  -[5.5 Workflow](#55-workflow-example-from-code-to-cicd)
- [6. Automated Tests](#6-automated-testing-and-its-role-in-the-cicd-pipeline)
  -[6.1 Tests in CI\CD](#61-purpose-of-tests-in-cicd)
  -[6.2 Type of tests](#62-types-of-tests-applied)
  -[6.3 Test Strategy](#63-test-strategy-and-suggestions-for-implementation)
  -[6.4 Benefits of CI\CD with tests](#64-benefits-of-integration-with-cicd)
- [7. [CI] DevSecOps - Continuous Integratrion Pipeline](#7-ci---continuos-integration-pipeline)
  -[7.1 Static Code Analysis - Sonar Qube](#71-static-code-analysis-with-sonarqube)
  -[7.2 Security Analysis - Synk](#72-security-scanning-with-snyk)
  -[7.3 Automated Tests in the CI Pipeline ](#73-tests)
  -[7.4 Build](#74-build)

# 1. Product Discovery

## 1.1 Product Vision

Currently, the software delivery process at Timenow Engenharia is largely manual, involving steps that are prone to human error, low traceability, and significant operational effort. This directly impacts the speed of delivering new features, increases the risk of failures in production, and hinders standardization across development teams.

To address these challenges, we propose an automated continuous delivery (CI/CD) solution using Azure DevOps, with an initial focus on building a robust Continuous Integration (CI) pipeline validated by automated tests. The image below illustrates the overall CI/CD flow, highlighting the CI stage — the main focus of this first phase of the project:

<div align="center">
  <img src="./images/business/CICD.png" alt="CI/CD Flow – Focus on Continuous Integration" width="80%">
  <br>
  <sub>Figure 1: CI/CD pipeline overview with emphasis on Continuous Integration (CI)</sub>
</div>

### a) **Is / Is Not**

| **Is**                                                       | **Is Not**                                         |
| ------------------------------------------------------------ | -------------------------------------------------- |
| A continuous delivery (CI/CD) automation solution            | A market-ready commercial product                  |
| A pipeline integrated with Azure DevOps                      | A task management tool                             |
| An application of DevOps best practices to the delivery flow | An infrastructure or performance monitoring system |
| A traceable and secure process for builds and tests          | A project with post-implementation support         |

### b) **Does / Does Not**

| **Does**                                                         | **Does Not**                                            |
| ---------------------------------------------------------------- | ------------------------------------------------------- |
| Automates build, unit testing, and integration processes         | Perform load or performance testing                     |
| Integrates frontend and backend repositories                     | Integrate with non-essential external APIs              |
| Validates pull requests with automated tests                     | Allow direct merges without review and approval         |
| Executes automated deployments to QAS and production (in stages) | Provide continuous maintenance or post-delivery support |
| Implements automatic rollback in case of failure                 | Replace manual review processes entirely                |

### c) **Product Objectives**

* Automate build and test stages with CI to reduce errors and speed up delivery
* Ensure traceability and version control through automated tagging
* Enforce code validation via automated testing in pull requests
* Standardize the delivery process across teams using auditable pipelines
* Provide a practical foundation for learning DevOps and modern software engineering practices
* Enable fast rollback in case of failures in production

## 1.2 Feature Brainstorming  

- **Automated CI Pipelines (YAML & Triggers):** Define YAML-based pipelines in each repo so that Azure DevOps automatically builds and tests code on every commit or pull request. For example, Azure Pipelines *"can automatically build and validate every pull request and commit"* ([Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=Azure%20Pipelines%20can%20automatically%20build,your%20Azure%20Repos%20Git%20repository)). Pipeline triggers are configured to run on pushes or PRs to the `develop` (and feature) branches ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=ambientes%20QAS%20e%20Produ%C3%A7%C3%A3o,os%20pipelines%20sejam%20acionados%20automaticamente)) ([Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=match%20at%20L291%20When%20you,CI%20run%20should%20be%20started)).  
- **Containerized Builds (Docker Integration):** Use Docker for reproducible builds and deployments. The pipeline should build Docker images for frontend and backend components and push them to a registry. Azure's built-in Docker task (Docker@2) makes it easy to log in to a container registry and then build and push images ([Docker@2 - Docker v2 task | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/docker-v2?view=azure-pipelines#:~:text=,an%20image%20to%20the%20registry)).  
- **Git Tag Versioning:** Implement automated versioning using Git tags. On each successful release (for example, after merging into a `release` branch), the pipeline should create or update a Git tag that identifies the new software version (and tag the Docker image). This aligns with the project deliverable to use *"um sistema de versionamento automático que utiliza tags no Git"* ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=4,de%20versionamento%20autom%C3%A1tico%20que%20utiliza)).  
- **Branch Protection & PR Workflow:** Enforce a strict Git Flow branching model. Protect the `develop` and `release` branches so that no direct commits are allowed; all changes go through pull requests. Use Azure Repos branch policies to require reviewers. For instance, policies can require a minimum number of approvers ([Git branch policies and settings - Azure Repos | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops#:~:text=Code%20reviews%20are%20important%20for,the%20code%2C%20with%20no%20rejections)) (or at least one peer approval ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Deve%20ser%20estabelecido%20um,aprova%C3%A7%C3%A3o%20de%20um%20membro%20da))) on each PR before merging. We also considered automatically running CI checks on PRs as a mandatory validation step.  
- **Automated Testing:** Integrate comprehensive test automation. Pipelines must run all unit tests (and integration tests, if applicable) automatically on each build. For example, the deliverables explicitly call for *"execução dos testes unitários automaticamente no pipeline de CI"* ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Integra%C3%A7%C3%A3o%20de%20Testes%20Unit%C3%A1rios%3A,automaticamente%20no%20pipeline%20de%20CI)). Test results and reports (e.g. code coverage) should be published as pipeline artifacts to give developers immediate feedback.  
- **Environment-Specific Deployment (QAS and Production):** Design a multi-stage pipeline with separate stages/environments. The first CD stage deploys artifacts to a QAS (Quality Assurance) environment for integration testing. Optionally, a second stage deploys to Production when ready. Azure DevOps supports multi-stage YAML pipelines with environments (e.g. "Dev" or "QA" and "Production") ([Tutorial: Create a multistage pipeline with Azure DevOps - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/create-multistage-pipeline?view=azure-devops#:~:text=You%20can%20use%20an%20Azure,to%20integrate%20approvals%20and%20checks)). In practice, we may have a **Build** stage (CI), a **QAS/Dev** stage (automatic deploy for testing), and a **Production** stage gated by a manual approval ([Tutorial: Create a multistage pipeline with Azure DevOps - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/create-multistage-pipeline?view=azure-devops#:~:text=,with%20a%20manual%20approval%20check)). Configuration (such as environment variables or secrets) is tailored per environment.  
- **Rollback & Recovery:** Plan for fast rollback in case of failures. For example, if a deployment to QAS or Production fails, we should be able to redeploy the last known-good release. Azure supports redeploying an earlier successful deployment from history ([Roll back on error to successful deployment - Azure Resource Manager | Microsoft Learn](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/rollback-on-error#:~:text=When%20a%20deployment%20fails%2C%20you,or%20the%20last%20successful%20deployment)). We would automate a pipeline step or script to re-deploy the previous version (e.g. using the same Git tag or previously built artifact) to recover from errors quickly.  
- **Performance Optimization:** Aim to keep build+test time under 5 minutes. To meet this constraint, we brainstormed techniques like parallelizing independent tasks, using incremental builds, and caching dependencies. For instance, Azure Pipelines offers **pipeline caching** so that dependencies (like npm modules or libraries) aren't re-downloaded each run ([Pipeline caching - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/release/caching?view=azure-devops#:~:text=Pipeline%20caching%20can%20help%20reduce,or%20thousands%20of%20network%20calls)). We also considered shallow Git checkouts and minimal agent images to reduce overhead.  
- **Security & Compliance:** Enforce strict security controls on the pipeline and repositories. Brainstormed measures included using Azure DevOps **security groups/RBAC** to limit who can edit pipelines or code, and protecting sensitive service connections (e.g. Azure or Docker registry credentials). By default, pipelines inherit project-level permissions (admins have full access, contributors can create pipelines, etc. ([Manage security in Azure Pipelines - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/policies/permissions?view=azure-devops#:~:text=Azure%20Pipelines%20security%20controls%20access,users%2C%20affecting%20all%20project%20pipelines))). We also planned branch policies and checks to ensure compliance (e.g. disallowing merges with failing builds or missing approvals) ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Deve%20ser%20estabelecido%20um,aprova%C3%A7%C3%A3o%20de%20um%20membro%20da)).  
- **Documentation & Practices:** As part of the CI/CD solution, provide clear documentation for developers. This includes a CI/CD workflow guide, instructions on creating pull requests (naming conventions, etc.), and how to interpret pipeline results. Though more of a deliverable than a runtime feature, we noted that "Documentação do Projeto" and PR guidelines were in the scope ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Descri%C3%A7%C3%A3o%20do%20Fluxo%20de,devem%20interagir%20com%20o%20sistema)). 

## 1.3 Features  
Based on the brainstorming, we defined the following core features in detail. Each feature is a self-contained capability of the CI/CD solution, described with its Azure DevOps implementation:

- **YAML-based Azure Pipelines (CI/CD):** Every pipeline (CI or CD) is defined in a version-controlled YAML file in the repo. This "pipeline as code" approach ensures transparency and traceability ([Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=You%20create%20a%20new%20pipeline,repository%20that%20your%20pipeline%20builds)). The YAML includes stages for building the code, running tests, and deploying. By storing the pipeline file in the repo, Azure DevOps automatically detects and runs it on push or PR events ([Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=match%20at%20L291%20When%20you,CI%20run%20should%20be%20started)). For example, on a PR to `develop`, the YAML triggers a CI build and test automatically (1.2 Feature Brainstorming

The following features were identified during brainstorming sessions to solve the core problems related to manual delivery processes and to enable Continuous Integration and Continuous Delivery (CI/CD) for the software development lifecycle:

    Continuous Integration triggered by commits to the develop branch.

    Automated validation of Pull Requests (PRs) through testing pipelines.

    Continuous Delivery to the QAS environment upon merges to the release branch.

    Protection of critical branches (develop and release) with enforced code reviews and restricted direct pushes.

    Pipeline execution logs and Git version tagging for traceability.

    Automated rollback procedures for production environment failures.

    Documentation and developer onboarding guides for CI/CD usage.

From the brainstorming, the following actionable features have been selected for implementation:

    CI Pipeline for Build & Test

        Triggered on every push to the develop branch.

        Executes unit and integration tests automatically.

    PR Validation Pipeline

        Ensures that all pull requests pass automated tests before merging.

        Requires approval from designated team members.

    Automated Deployment to QAS

        On merge into release branch, triggers automatic deployment to QAS.

        Includes rollback configuration in case of failure.

    Branch Protection Rules

        Prevents direct pushes to develop and release.

        Enforces PR-based changes with mandatory review.

    Execution Logs and Git Tagging

        All pipeline executions are logged.

        Builds are versioned using Git tags for better traceability.

    Manual Deployment Procedure

        Backup option for QAS and Production environments.

        Documented fallback for deployment in case of pipeline failure.

## 1.4 Feature Sequencing
  
The implementation will follow a structured sequence to ensure stability and progressive integration:

    CI Pipeline Setup

        Basic pipeline for automatic builds and tests.

        Connected to develop branch.

    PR Validation

        Set up rule-based validation.

        Integration of test results into the review workflow.

    CD to QAS

        Deploy on merge to release.

        Monitor for successful deployments.

    Branch Protection Configuration

        Enforce rules on develop and release.

        Introduce required code reviews and test pass conditions.

    Versioning and Logging

        Add tagging logic for successful builds.

        Store logs for auditing purposes.

    Rollback Plan & Manual Deployment

        Document rollback procedures.

        Enable manual deploys as a backup.
[Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=Azure%20Pipelines%20can%20automatically%20build,your%20Azure%20Repos%20Git%20repository)) ([Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=match%20at%20L291%20When%20you,CI%20run%20should%20be%20started)). We will set up separate YAML files or pipelines for the frontend and backend repos.  
- **Continuous Integration & Automated Builds:** The CI feature means that on every code change (commit or PR), an automated build is triggered. Azure DevOps will check out the code and run the build tasks defined (for example `npm build` or `dotnet build`). As noted in Azure's documentation, *"Azure Pipelines can automatically build and validate every pull request and commit"* ([Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=Azure%20Pipelines%20can%20automatically%20build,your%20Azure%20Repos%20Git%20repository)). Build artifacts (e.g. compiled binaries, Docker images, or npm packages) are produced and optionally published as pipeline artifacts for use in later stages. CI validation also includes linting and static analysis if configured.  
- **Automated Test Execution:** Unit tests (and integration tests, where applicable) are run as part of the CI build. We configure test tasks in the pipeline (e.g. `npm test`, `dotnet test`, `pytest`, etc.) and collect results. Passing tests are required for the build to succeed. Test reports and coverage results are published. This meets the requirement for *"integração de testes unitários"* ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Integra%C3%A7%C3%A3o%20de%20Testes%20Unit%C3%A1rios%3A,automaticamente%20no%20pipeline%20de%20CI)). Test failures fail the build, providing immediate feedback. We will use Azure Pipelines' Test tasks or report publishing to display test results in the build summary.  
- **Docker Containerization & Registry Integration:** Both the build and deployment process are containerized. In the CI pipeline, we include tasks to build Docker images of the application components. For example, using the `Docker@2` task, we log in to our container registry (e.g. Azure Container Registry) and run `docker build` and `docker push` in one step ([Docker@2 - Docker v2 task | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/docker-v2?view=azure-pipelines#:~:text=,an%20image%20to%20the%20registry)). This ensures consistent environments. Docker images are tagged with identifiers like build ID or Git tag. The pipeline then pushes these images to a secure registry. On the CD side, the pipeline pulls these images to deploy to environments (QAS/Prod). Using containers also simplifies rollback (just deploy an older image).  
- **Git Tag Versioning:** We implement an automatic versioning scheme using Git tags. On every release (typically when merging `develop` into `release`), the pipeline will create a Git tag that encodes the new version number (for example, semantic versioning 1.2.3). This aligns with the project deliverable *"sistema de versionamento automático que utiliza tags no Git"* ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=4,de%20versionamento%20autom%C3%A1tico%20que%20utiliza)). The tag is pushed to the repository and may also be applied to the corresponding Docker image. Version tags allow us to trace exactly which code and image were deployed. We will store version metadata (e.g. semantic version) in the pipeline variables or a version file, and use a script step to create the annotated Git tag.  
- **Branch Protection and Pull Request Workflow:** The `develop` and `release` branches are protected by branch policies. We configure Azure Repos branch policies so that no direct pushes are allowed to these branches; all changes must come through pull requests. Policies enforce at least one (or more) code reviewer approval before a PR can be completed ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Deve%20ser%20estabelecido%20um,aprova%C3%A7%C3%A3o%20de%20um%20membro%20da)) ([Git branch policies and settings - Azure Repos | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops#:~:text=Code%20reviews%20are%20important%20for,the%20code%2C%20with%20no%20rejections)). We also require that the CI build succeeds before allowing the merge (a build validation policy). For example, the policy *"Require a minimum number of reviewers"* is enabled ([Git branch policies and settings - Azure Repos | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops#:~:text=Code%20reviews%20are%20important%20for,the%20code%2C%20with%20no%20rejections)). We will also disable "allow requestors to approve their own PR" to ensure segregation of duties. These rules guarantee that only reviewed and tested code reaches the protected branches.  
- **Environment-Specific Deployment Pipeline:** The CD (deployment) pipeline has distinct stages for each target environment. At minimum, we include a **QAS** (Quality Assurance/Test) environment. Upon every merge to `develop`, after a successful build, the pipeline automatically deploys the new release to QAS for further validation. If configured, a separate **Production** stage deploys from the `release` branch, but requires a manual approval (promote only after testing). We use Azure Pipelines **stages** and **environments** to model this. For example, the pipeline might have stages "Build", "Deploy to QAS", and "Deploy to Production". The production stage will have an approval check before execution. This follows the multi-stage pattern (Dev → Staging → Prod) described in Microsoft's examples ([Tutorial: Create a multistage pipeline with Azure DevOps - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/create-multistage-pipeline?view=azure-devops#:~:text=,with%20a%20manual%20approval%20check)). Each environment has its own configuration (connection strings, keys, etc.) supplied through Azure DevOps Library or variable groups.  
- **Rollback and Recovery Procedures:** The system includes a rollback mechanism. In the event a deployment fails in QAS or Production (for instance, due to a misconfiguration or bug), the pipeline can trigger a rollback step. Practically, this means redeploying the last known-good release. Azure supports redeployment by running an earlier successful release again ([Roll back on error to successful deployment - Azure Resource Manager | Microsoft Learn](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/rollback-on-error#:~:text=When%20a%20deployment%20fails%2C%20you,or%20the%20last%20successful%20deployment)). We will script a step in the pipeline (or use the *"Redeploy"* feature) to fetch the previous release's artifacts (or container image tagged by version) and deploy that. This ensures quick recovery: rather than fixing the current failure immediately, we revert to the last stable state and then investigate the failure separately. All rollback actions are logged in the pipeline history for auditing.  
- **Performance Constraints (Fast Builds):** To keep end-to-end CI time under 5 minutes, we optimize the pipeline. Key tactics include: enabling **pipeline caching** for dependencies so builds skip redundant downloads ([Pipeline caching - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/release/caching?view=azure-devops#:~:text=Pipeline%20caching%20can%20help%20reduce,or%20thousands%20of%20network%20calls)), using lightweight build agents, and running independent test suites in parallel jobs. We will also use shallow Git fetch (checkout with limited depth) to speed up cloning. Wherever possible, we push build artifacts (e.g. compiled binaries) rather than rebuilding from scratch in downstream jobs. These practices help meet the stringent performance goal. Azure's guidance notes that caching is effective when cache restore/save is faster than rebuilding ([Pipeline caching - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/release/caching?view=azure-devops#:~:text=Pipeline%20caching%20can%20help%20reduce,or%20thousands%20of%20network%20calls)), so we will tune cache keys (e.g. based on package lockfiles) accordingly.  
- **Security and Compliance Enforcement:** The pipeline enforces security at every level. For repository access, only authorized users (through Azure DevOps security groups) have permission to push code or approve PRs. For pipeline execution, service connections (to deploy resources or push images) are limited to specific identities. Azure Pipelines uses a hierarchy of security groups: administrators can do anything, contributors can run pipelines, and readers can only view ([Manage security in Azure Pipelines - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/policies/permissions?view=azure-devops#:~:text=Azure%20Pipelines%20security%20controls%20access,users%2C%20affecting%20all%20project%20pipelines)). We will configure these roles so that only designated build accounts can modify pipeline definitions, and only specific release managers can approve production deployments. In addition, we will use secure variables and key vault integrations for secrets (so secrets are never exposed in logs). All changes to pipeline YAML files themselves also go through the Git process, ensuring they cannot be altered without review. These measures enforce the project's compliance requirements (as noted in the objectives) and protect the delivery process.  

Each of these features is implemented using Azure DevOps services and integrates with our Git Flow model. Together, they form a complete automated delivery pipeline that builds, tests, and deploys code with minimal manual intervention.

To implement the above features in an effective order, we plan the following sequence of steps. Each step builds on the previous ones, ensuring an incremental rollout of capabilities:

1. **Establish Repository Structure and Branch Policies.** Create the `develop` and `release` branches in both repos and configure Azure Repos policies to protect them. For example, enable a policy that *"requires at least one approval"* on pull requests ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Deve%20ser%20estabelecido%20um,aprova%C3%A7%C3%A3o%20de%20um%20membro%20da)) and disable direct pushes. Also set up CI triggers so that pushes and PRs to feature/develop branches will invoke a build ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=ambientes%20QAS%20e%20Produ%C3%A7%C3%A3o,os%20pipelines%20sejam%20acionados%20automaticamente)). This lays the foundation of Git Flow and ensures only reviewed code is integrated.  
2. **Create Base CI Pipeline (YAML).** Write the initial Azure Pipelines YAML file for the frontend repo (and similarly for backend). This pipeline includes basic build steps (compile, restore, etc.) but initially without tests. Commit the YAML to the `develop` branch. Verify that Azure DevOps detects it and automatically runs a build on push ([Build Azure Repos Git repositories - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#:~:text=match%20at%20L291%20When%20you,CI%20run%20should%20be%20started)). Confirm that the pipeline is running and producing expected output.  
3. **Integrate Automated Unit Tests.** Extend the CI pipeline to run unit tests. Add tasks to execute the test suite and publish test results. Ensure that a build fails if tests fail. This fulfills the automated testing requirement ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=%E2%97%8F%20Integra%C3%A7%C3%A3o%20de%20Testes%20Unit%C3%A1rios%3A,automaticamente%20no%20pipeline%20de%20CI)). At this stage, developers can get immediate feedback on code changes via the pipeline. Monitor build times to ensure tests don't exceed our performance budget.  
4. **Add Docker Build and Artifact Steps.** Modify the pipeline to build Docker images for the application. Add a step to log into the container registry and use the Docker build task to create and push images ([Docker@2 - Docker v2 task | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/docker-v2?view=azure-pipelines#:~:text=,an%20image%20to%20the%20registry)). Also tag the image with the build ID or commit SHA. As an interim deliverable, allow manual review of the image in the registry. This ensures our CI produces a deployable artifact (the container image).  
5. **Implement Git Tagging in Pipeline.** Enhance the pipeline so that when code is merged into `develop` (or into a `release` branch), it automatically creates a Git tag for the version. We may use build tasks or scripts to generate a semantic version (or use the build number) and run `git tag` and `git push`. This realizes the automatic versioning feature ([TAPI.docx.pdf](file://file-PtrdR66Q8zEHr2gxzT4PKb#:~:text=4,de%20versionamento%20autom%C3%A1tico%20que%20utiliza)). Verify that tagged releases correspond to pipeline runs.  
6. **Configure Continuous Delivery to QAS.** Create the deployment stage that takes the built image and deploys it to the QAS environment. This can be done via Azure CLI/PowerShell or Kubernetes deployments as appropriate. Integrate this stage into the same YAML pipeline (multi-stage) or a separate release pipeline. Ensure that after a successful CI build on `develop`, the artifact is automatically deployed to QAS. This closes the CI/CD loop for the first environment.  
7. **Enforce PR Validation Builds.** Ensure that pull request validation is running. If not done already, create a separate "PR build" pipeline or condition in the YAML so that a pipeline run is triggered on PR creation (not just on merge). Azure DevOps may require a branch policy *"build validation"*. Confirm that no PR can be completed unless the CI build (including tests) passes.  
8. **Add Production Deployment Stage with Approval.** (Optional/Advanced) Add a Production stage to the pipeline that deploys to the production environment when code is merged into `release`. Make this stage contingent on a manual approval check. This implements the *"approval and checks"* process described in the multi-stage tutorial ([Tutorial: Create a multistage pipeline with Azure DevOps - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/create-multistage-pipeline?view=azure-devops#:~:text=,with%20a%20manual%20approval%20check)). Only after QA sign-off and approval should the pipeline proceed to this stage. Test this by creating a `release` merge and ensuring the approval gate works.  
9. **Implement Rollback Mechanism.** Introduce scripts or pipeline logic to handle rollbacks. For example, add a step that, on deployment failure, invokes Azure CLI to redeploy the last successful release. Use Azure DevOps' release history to find the previous deployment and redeploy it ([Roll back on error to successful deployment - Azure Resource Manager | Microsoft Learn](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/rollback-on-error#:~:text=When%20a%20deployment%20fails%2C%20you,or%20the%20last%20successful%20deployment)). Test this by simulating a failure and confirming the system reverts to the prior version.  
10. **Optimize Pipeline Performance.** Monitor the overall build time and verify it stays under 5 minutes. If not, apply optimizations: add pipeline caching tasks for dependencies ([Pipeline caching - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/release/caching?view=azure-devops#:~:text=Pipeline%20caching%20can%20help%20reduce,or%20thousands%20of%20network%20calls)), run tests in parallel where possible, and adjust agent resources. For example, enable the `Cache` task for npm or NuGet packages so that subsequent builds are faster. Measure and tune until the build+test time reliably meets the target.  
11. **Harden Security and Finalize Permissions.** Review and tighten all security settings. Assign Azure DevOps groups so that only intended users can queue pipelines, edit pipelines, or approve releases ([Manage security in Azure Pipelines - Azure Pipelines | Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/pipelines/policies/permissions?view=azure-devops#:~:text=Azure%20Pipelines%20security%20controls%20access,users%2C%20affecting%20all%20project%20pipelines)). Secure service connections by granting access only to the pipeline's service identity. Finally, lock down the branch policies to prevent any bypass. This completes the compliance and security enforcement for the CI/CD system.  

Each step is documented with a checklist and, where applicable, references.  By following this sequence, the team incrementally builds up the CI/CD solution—starting with basic automated builds and ending with a secure, fast, fully automated delivery pipeline that meets all project goals.
  
## 1.5 Product Canvas

This Product Canvas outlines a strategic initiative to modernize and streamline the software delivery process through the implementation of a robust CI/CD pipeline using Azure DevOps. The current workflow relies heavily on manual tasks that introduce delays, inconsistencies, and increased risk of production failures. By automating key phases such as testing, building, and deployment, this project aims to bring greater efficiency, traceability, and quality assurance to the delivery lifecycle. The canvas captures the problem context, desired outcomes, key stakeholders, and scope, while also detailing the minimum viable product (MVP), expected deliverables, and required prerequisites to ensure successful implementation. It serves as both a communication tool and a planning guide, aligning technical execution with business value.

### Context
Manual and inconsistent software delivery processes have led to recurring issues in deployment quality, delays in feature releases, and an increased burden on developers and testers. These challenges are especially critical in academic-industry collaborative environments, where the delivery process must serve both educational and operational goals.

### Vision
This project aims to automate the entire software delivery pipeline using Azure DevOps, integrating frontend and backend repositories into a unified Continuous Integration and Continuous Delivery (CI/CD) system. The automation will ensure rapid, safe, and repeatable deployments while enforcing quality gates, versioning policies, and rollback mechanisms.

## Product Objectives

| Objective | Description |
|----------|-------------|
| CI/CD Implementation | Set up and configure CI/CD pipelines for both frontend and backend repositories. |
| Automation of Tests and Builds | Integrate automated unit, integration, and functional testing into the CI pipeline. |
| Secure Release Process | Protect branches like `develop` and `release` with mandatory Pull Request workflows and automated validation checks. |
| Deployment Automation | Enable push-button or automatic deployments to QAS and Production environments, with rollback capability. |
| Documentation | Provide clear documentation for contributors and DevOps practitioners, including guides, pipeline configs, and workflow rules. |

## Target Users

| Group | Role |
|-------|------|
| Engineering Students | Contributors to software development and DevOps tasks. |
| Timenow Technical Team | Evaluators of deliverables, system maintainers, and DevOps advisors. |

These users need an environment that is both production-grade and educational, allowing experimentation while preserving delivery quality.

## Problem Statement

Manual delivery processes create friction during integration and deployment. Developers must handle builds, tests, and deployment steps manually, which leads to:

- Inconsistent environments and results.
- High error rates during production releases.
- Inefficient use of developer and tester time.
- Lack of transparency in delivery stages and deployment history.

## Proposed Solution

To mitigate these challenges, the project proposes a structured CI/CD automation framework that includes:

- CI pipelines that trigger builds and run automated tests on code push or PR.
- CD pipelines that deploy artifacts automatically to staging (QAS) and production environments.
- Pull request enforcement with required reviewers and test passes before merging.
- Git tag-based versioning integrated into the pipeline.
- Rollback automation using deployment slots or previous builds in case of failure.
- Monitoring hooks for each step of the pipeline (test results, build status, deployment logs).

## Technical Scope (Detailed)

| Area | Deliverables |
|------|--------------|
| **CI/CD Pipeline Configuration** | YAML-based Azure Pipelines for backend and frontend, with environment-specific stages and conditional triggers. |
| **Automated Testing** | Unit tests (Jest, PyTest, etc.), API tests (Postman or REST-assured), and code coverage reports integrated into pipeline. |
| **Infrastructure** | Environments configured in Azure App Services or Containers; use of deployment slots for zero-downtime. |
| **Versioning** | Automatic semantic versioning based on commit history and Git tags, recorded in changelogs. |
| **Security & Governance** | Protected branches with enforced PR approvals, required successful builds/tests before merge. |
| **Documentation** | DevOps workflow guides, "How to contribute" documentation, pipeline architecture diagrams, and rollback protocols. |

## Minimum Viable Product (MVP)

To validate the effectiveness of the automation process, the MVP includes:

- CI pipelines for both frontend and backend.
- CD pipeline for automatic deployment to QAS upon successful PR merge.
- Manual approval step for Production deployment.
- Automatic testing with success criteria enforcement.
- Version tagging and changelog generation.
- Basic monitoring logs (console output, build/test stats).
- README guides for every repository explaining the CI/CD flow.

## Study Materials and References

| Resource | Purpose |
|---------|---------|
| [Azure DevOps Docs](https://learn.microsoft.com/en-us/azure/devops/pipelines/) | Official pipeline and deployment guide |
| [GitHub Actions vs Azure Pipelines](https://docs.github.com/en/actions/using-workflows/about-workflows) | Workflow comparison |
| [Git Flow Model](https://nvie.com/posts/a-successful-git-branching-model/) | Branch strategy reference |
| [Semantic Release](https://semantic-release.gitbook.io/) | Automating version management and changelogs |

## Preconditions for Execution

| Requirement | Details |
|-------------|---------|
| DevOps Access | All contributors must have proper access to Azure DevOps and project permissions configured. |
| Local Setup | Development environments must be containerized and standardized using Docker or DevContainers. |
| Testing Criteria | All features must include unit and integration tests with >80% coverage. |
| Review Protocols | Pull requests must have at least 1 reviewer approval and pass CI before merging. |
| Rollback Plan | Deployments must include version rollback steps or automated fallbacks using slots. |

## Expected Benefits

- **Efficiency:** Reduced delivery time and effort through automation.
- **Reliability:** Higher confidence in releases with tested and versioned deployments.
- **Consistency:** Unified process across teams and components (frontend/backend).
- **Reusability:** Pipelines and configuration can be reused across projects and future initiatives.
- **Education:** Students gain hands-on experience with DevOps tools and practices.

##  Validation Strategy

| Step | Method |
|------|--------|
| Technical Reviews | Weekly check-ins with the Timenow team and professors to review pipeline structure and logs. |
| Staging Deploys | Regular QAS deployments from `develop` branch, tested by functional testers. |
| Final Production Test | Controlled Production deployment via `release` branch, with rollback validation. |
| Adoption Indicator | At least 80% of delivery actions executed through pipelines by end of the sprint cycle. |

By implementing a CI/CD pipeline integrated with Azure DevOps, this project addresses critical pain points in the software delivery process—replacing error-prone manual tasks with automated, traceable, and scalable workflows. The Product Canvas ensures that all stakeholders share a common vision of the problem, the proposed solution, and the expected benefits, from improved development efficiency to enhanced deployment reliability. With clearly defined deliverables, validation criteria, and roles, the initiative provides a practical roadmap toward adopting DevOps best practices in a real-world setting. This foundation will not only enable faster and safer releases but also prepare students and the partner institution for long-term digital transformation.

## 1.6 Use case

In order to ensure that the proposed CI/CD automation solution effectively addresses the real needs of its users, a set of representative use cases has been identified. These use cases illustrate typical interactions between users and the automated delivery pipeline, covering both routine operations and exceptional scenarios. By mapping these use cases, we aim to validate that the pipeline supports core delivery workflows such as code integration, testing, deployment, rollback, and versioning, while also maintaining security, auditability, and development agility. Each use case is described with its actors, triggers, expected outcomes, and system responsibilities.

## Use Case 01 – Trigger Continuous Integration Pipeline

### Purpose
Automatically trigger the CI pipeline on every push to the `develop` branch to ensure the code is built and tested continuously.

### Actors
| Actor     | Description                            |
|-----------|----------------------------------------|
| Developer | Pushes new code to `develop`           |
| CI/CD     | Executes the pipeline (build + tests)  |

### Preconditions
- Developer has write access to the repository.
- `develop` branch is protected and configured for CI.
- CI pipeline is already defined in `.yaml` or equivalent config file.

### Main Flow
| Step | Description |
|------|-------------|
| 1    | Developer pushes code to the `develop` branch. |
| 2    | CI/CD system detects the push event. |
| 3    | Pipeline is automatically triggered. |
| 4    | Build process executes. |
| 5    | Automated tests are run. |
| 6    | Developer receives feedback from the pipeline. |

### Alternate Flows
| Flow ID | Condition | Action |
|---------|-----------|--------|
| 3a      | Pipeline fails to start | Notify DevOps team for investigation. |
| 5a      | Tests fail | Notify developer; block merge until issues are fixed. |

### Postconditions
- CI pipeline completes execution within 5 minutes.
- Results are logged and visible in the CI/CD interface.

### 💡 Example
A developer pushes a feature to `develop`. The CI pipeline starts automatically, runs all tests, and shows "Success" in under 4 minutes. The merge is allowed to continue.

## Use Case 02 – Validate Pull Requests with Automated Tests

### Purpose
Ensure that only validated and working code is merged into protected branches using automated tests in pull requests.

### Actors
| Actor        | Description                             |
|--------------|-----------------------------------------|
| Developer    | Creates and updates pull requests       |
| Code Reviewer| Approves code after analysis            |
| CI/CD        | Validates PR with automated testing     |

### Preconditions
- A protected branch (`develop` or `release`) exists.
- Branch protection rules require passing status checks and reviews.

### Main Flow
| Step | Description |
|------|-------------|
| 1    | Developer creates a pull request to `develop` or `release`. |
| 2    | CI/CD system runs automated tests on the PR. |
| 3    | Test results are reported in the PR UI (e.g., GitHub Checks). |
| 4    | Reviewer inspects the code and test results. |
| 5    | PR is approved and ready to merge. |

### Alternate Flows
| Flow ID | Condition | Action |
|---------|-----------|--------|
| 2a      | CI system not triggered | PR cannot be approved until pipeline is reconfigured. |
| 3a      | Tests fail | Mark PR as failing; request changes. |
| 4a      | Reviewer requests changes | Developer must fix and update the PR. |

### Postconditions
- Only approved PRs with passing tests are eligible for merge.
- Direct pushes are blocked on protected branches.

### 💡 Example
A developer opens a PR to `release`. CI/CD runs unit and integration tests, which pass. A reviewer approves the PR, and it becomes eligible for merge.

## Use Case 03 – Automatic Deployment to QAS

### Purpose
Deploy new releases automatically to the QAS environment after successful merges into the `release` branch.

### Actors
| Actor           | Description                              |
|------------------|------------------------------------------|
| Technical Manager | Oversees deployment strategy           |
| CI/CD System     | Executes automated deployment to QAS     |

### Preconditions
- `release` branch is protected and accepts only approved PRs.
- CI/CD is configured with deploy steps to QAS environment.
- QAS environment is accessible and stable.

### Main Flow
| Step | Description |
|------|-------------|
| 1    | A merge occurs in the `release` branch. |
| 2    | CI/CD detects the merge and starts the deploy pipeline. |
| 3    | Application is built and deployed to the QAS environment. |
| 4    | Deployment logs and output are stored. |
| 5    | CI/CD creates a Git tag for traceability. |

### Alternate Flows
| Flow ID | Condition | Action |
|---------|-----------|--------|
| 3a      | Deployment fails | Notify DevOps team; block further merges. |
| 4a      | QAS unavailable | Retry deploy or notify system administrator. |

### Postconditions
- The new version is deployed to QAS.
- Git tag marks the version deployed.
- Logs ensure full traceability of what was deployed and when.

### 💡 Example
A new feature is merged into `release`. CI/CD starts a job that deploys the latest code to QAS, applies database migrations, and marks the release as `v1.2.0` with a Git tag.

The use cases presented above confirm that the CI/CD automation framework not only meets the technical requirements of a robust delivery pipeline but also aligns with the practical workflows of developers, testers, and DevOps stakeholders. From automated testing and deployment to controlled production releases, the system supports safe, scalable, and traceable software delivery. These scenarios serve as both validation artifacts and operational guides, helping users understand what the system is expected to do and how to interact with it under real-world conditions. Together, they ensure that the automation pipeline is not just functional, but usable and aligned with the project's long-term goals.

# 2. Requirements Gathering and Solution Architecture

## 2.1 Definition of Personas

This section presents the personas identified during the study process for CI/CD automation at Timenow Engenharia. They represent real user profiles who interact directly with software delivery processes and whose needs, pain points, and expectations guide project and development decisions.

The definition of these personas was based on information gathered during the workshop held with the Timenow partner, as well as the first sprint meeting, where the company’s current delivery pipeline flows were presented. From these conversations, it was possible to infer the predominant profiles and better understand the roles involved. Although no formal data collection was conducted, these interactions provided relevant insights to create personas aligned with the observed reality.

The three personas described below — Engineering Lead, Development Intern, and Quality Assurance Specialist — were selected for representing key profiles critical to the success of this initiative.

### Persona 1: Software Engineering Lead

* **Name:** Mariana Torres
* **Age:** 36
* **Marital Status:** Married, mother of two
* **Role:** Senior Software Engineer
* **Experience:** 10 years in the field

**Behavior:**
Mariana is focused on optimizing processes and reducing production errors. She is a strong advocate of DevOps best practices and values clear documentation, standardization, and traceability throughout development workflows.

**Needs:**

* Ensure secure and auditable implementation of CI/CD pipelines
* Reduce deployment time and eliminate manual errors
* Increase delivery quality and predictability for both internal and external clients

**Key Performance Indicators (KPIs):**

* **Pull Request Approval Adherence Rate:** Measures the percentage of pull requests that follow the established review and approval workflow.
* **Mean Time to Rollback:** Average time taken to revert a failed deployment in staging or production, reflecting incident recovery efficiency.

<div align="center">
  <sub>Figure 1: Mariana Torres – Software Engineering Lead</sub><br>
  <img src="./images/business/Mariana Torres.png" alt="Mariana Torres" width="60%">
  <br>
  <sup>Source: Prepared by the authors</sup>
</div>

### Persona 2: Software Development Intern

* **Name:** Pedro Henrique Silva
* **Age:** 21
* **Marital Status:** Single
* **Role:** Software Engineering Intern
* **Education:** Undergraduate student in his penultimate year

**Behavior:**
Pedro is proactive and curious, always eager to learn new technologies and apply them in practice. Although he struggles with more complex CI/CD tools, he shows a strong willingness to grow and contribute.

**Needs:**

* Clearly understand how to build and manage pipelines in Azure DevOps
* Receive practical guidance and concise documentation to contribute safely
* Consolidate technical knowledge to grow professionally and secure a full-time position

**Key Performance Indicators (KPIs):**

* **Documentation Engagement Score:** Frequency and correctness of PRs that follow documented standards (e.g., naming, tagging, branch strategy).
* **Mentor Feedback Index:** Qualitative rating provided by technical mentors based on code submissions, evolution, and participation in CI/CD-related tasks.

<div align="center">
  <sub>Figure 2: Pedro Henrique Silva – Software Development Intern</sub><br>
  <img src="./images/business/Pedro Henrique.png" alt="Pedro Henrique Silva" width="60%">
  <br>
  <sup>Source: Prepared by the authors</sup>
</div>

### Persona 3: Software Quality Assurance Specialist (QA)

* **Name:** Rafael Almeida
* **Age:** 30
* **Marital Status:** Single
* **Role:** QA Analyst
* **Experience:** 7 years in automated testing and quality assurance

**Behavior:**
Rafael is rigorous in validating deliveries. He strongly advocates for fully automated testing and does not allow code to be released without formal quality approval, always aiming for stability in production environments.

**Needs:**

* Have clear visibility of test failures within the CI/CD pipeline
* Robustly automate unit and integration testing
* Ensure fast rollbacks in case of failures in QAS or production environments

**Key Performance Indicators (KPIs):**

* **Test Coverage per Module:** Measures the percentage of code covered by automated unit and integration tests.
* **Production Bug Escape Rate:** Number of defects reported in production that were not detected in earlier test stages, per sprint.

<div align="center">
  <sub>Figure 3: Rafael Almeida – Software QA Specialist</sub><br>
  <img src="./images/business/Rafael Almeida.png" alt="Rafael Almeida" width="60%">
  <br>
  <sup>Source: Prepared by the authors</sup>
</div>

## 2.2 User Journey

This section presents the user journey for the proposed automated CI/CD solution, based on the experiences and goals of three distinct personas: a software engineering lead, a QA specialist, and a software development intern. The journey is structured using the Objectives – Needs – Feelings – Barriers framework, offering a human-centered view of how each persona interacts with the system throughout its lifecycle. This approach enables a deeper understanding of user motivations and frustrations, helping identify opportunities to improve adoption, performance, and satisfaction. Each stage—from discovery to scale—reflects a specific moment in the user’s relationship with the solution, ensuring that the technical implementation stays aligned with real user experiences.

<div align="center">
  <sub>Figure X: User journey</sub><br>
  <img src="./images/business/user-journey.png" alt="User Journey" width="60%">
  <br>
  <sup>Source: Prepared by the authors</sup>
</div>

By mapping the user journey through clear objectives, concrete needs, emotional states, and encountered barriers, we ensure that the CI/CD solution addresses not only functional requirements but also user experience. This framework reveals that successful adoption relies on more than just automation—it depends on feedback cycles, trust in the system, and the ease with which users can learn and evolve. Aligning the solution with the challenges faced by each persona allows teams to deliver value more effectively, reduce friction in software delivery, and foster a culture of continuous improvement. The insights derived from this journey will guide the design, implementation, and communication strategies throughout the project.

## 2.3 User Stories

This section presents user stories developed from three distinct personas involved in software development teams. Each story follows the **INVEST** model, which states that a good user story should be:

- **I – Independent:** Can be developed separately.
- **N – Negotiable:** Can be adjusted through team discussion.
- **V – Valuable:** Delivers real value to the user.
- **E – Estimable:** Can be estimated accurately.
- **S – Small:** Can be implemented within a few days.
- **T – Testable:** Can be validated using clear acceptance criteria.

## Persona 1: Mariana Torres – Software Engineering Lead

**Profile**:  
Mariana is a senior software engineer focused on standardization, traceability, and quality in software delivery. She leads a development team and advocates for modern DevOps practices such as automation, documentation, and auditable pipelines.

**Main goals**:
- Ensure secure and traceable CI/CD pipelines.
- Reduce deployment time and eliminate manual errors.
- Monitor and improve delivery KPIs.

### User Stories – Mariana Torres

| ID   | User Story | Acceptance Criteria |
|------|------------|---------------------|
| MT01 | As a software engineering lead, I want CI/CD pipelines to be versioned and auditable so that we can ensure traceability and compliance with internal policies. | - Execution logs include timestamp and author <br> - Pipeline versioning via Git <br> - Pull requests required for any pipeline change |
| MT02 | As a software engineering lead, I want to automate all manual deployment steps to reduce delivery time and prevent human errors. | - Manual tasks replaced by automated jobs <br> - 30% reduction in average deployment time <br> - Automatic rollback on staging failures |
| MT03 | As a software engineering lead, I want to monitor indicators such as PR approval rate and mean time to rollback to support data-driven decisions. | - Dashboard updated per sprint <br> - Alerts for threshold violations <br> - Integrated with company metrics platform |
| MT04 | As a software engineering lead, I want pipeline configuration changes to require mandatory peer review so that we reduce risks in production. | - Review enforced through branch policies <br> - All changes require 2 approvals <br> - Audit log accessible to leads |


## Persona 2: Pedro Henrique Silva – Software Development Intern

**Profile**:  
Pedro is a proactive and curious intern who is still learning complex tools such as Azure DevOps. His growth depends on the clarity of documentation, understandable processes, and frequent feedback from mentors.

**Main goals**:
- Learn to build and manage pipelines.
- Contribute safely to projects.
- Consolidate technical knowledge.

### User Stories – Pedro Henrique Silva

| ID   | User Story | Acceptance Criteria |
|------|------------|---------------------|
| PH01 | As a software development intern, I want access to practical and concise documentation on creating pipelines in Azure DevOps so I can contribute safely to projects. | - Step-by-step tutorials with visuals <br> - Examples of common mistakes <br> - Available in the official repository |
| PH02 | As a software development intern, I want to receive constructive reviews on my CI/CD-related PRs so that I can improve based on feedback. | - Comments based on best practices <br> - Reviews tied to mentorship index <br> - Response time under 48 hours |
| PH03 | As a software development intern, I want a sandbox environment with simulated pipelines so that I can test safely without affecting the production system. | - Isolated environment from production <br> - Allows mock executions <br> - Automatically reset daily |
| PH04 | As a software development intern, I want access to a CI/CD checklist to make sure my contributions follow standards. | - Checklist available on the project wiki <br> - Includes naming, tagging, and branching rules <br> - Must be reviewed during PR submission |


## Persona 3: Rafael Almeida – Software QA Specialist

**Profile**:  
Rafael is a quality assurance expert focused on automation and production stability. He advocates for rigorous testing in the CI/CD process and demands full visibility into failures to avoid unstable releases.

**Main goals**:
- Ensure visibility into test results in the pipeline.
- Automate unit and integration tests.
- Execute fast rollbacks when needed.

### User Stories – Rafael Almeida

| ID   | User Story | Acceptance Criteria |
|------|------------|---------------------|
| RA01 | As a QA specialist, I want to receive detailed alerts about failures in automated tests within the pipeline so that I can act quickly and prevent production issues. | - Alert sent via Slack or email <br> - Includes commit, author, and log link <br> - Triggered within 1 minute |
| RA02 | As a QA specialist, I want each module to have at least 80% test coverage to release safer versions. | - Automated coverage check per build <br> - Builds blocked if coverage < 80% <br> - Coverage shown in dashboard |
| RA03 | As a QA specialist, I want version rollbacks to execute in under 2 minutes to minimize impact in case of failures. | - Rollback triggered by button in pipeline <br> - Rollback time tracked per sprint <br> - Logs and justifications stored |
| RA04 | As a QA specialist, I want automated tests to run in parallel to reduce total execution time during builds. | - CI/CD runs tests in parallel <br> - Build time reduced by 40% <br> - No drop in test reliability |


## Conclusion

The user stories in this document were crafted based on realistic personas that represent varying levels of technical maturity and responsibility within agile software teams. Applying the **INVEST** model enabled the creation of stories that are clear, valuable, and testable, helping to build a more efficient and meaningful product backlog.

By aligning each story with the specific **goals and KPIs** of its respective persona, we improve traceability between real needs and technical solutions. This alignment supports better prioritization, fosters continuous improvement, and enhances collaboration and delivery quality across the development lifecycle.

## 2.4 Functional Requirements

&emsp;This section lists the core functionalities that the solution must implement in order to achieve the project's objectives. Each requirement is described from the user's perspective, following the user story format to ensure clarity and traceability.

| ID    | User Story                                                                 | Priority | Acceptance Criteria |
|-------|-----------------------------------------------------------------------------|----------|----------------------|
| US01  | As a developer, I want each push to the `develop` branch to trigger the CI pipeline, so that builds and tests run automatically. | Must     | CI pipeline runs automatically on each push to `develop`. |
| US02  | As a reviewer, I want pull requests to be validated by automated tests, so that only functional code is merged. | Must     | PRs require passing tests to be approved. |
| US03  | As a product manager, I want successful merges in `release` to be deployed automatically to QAS, so that we can test features before production. | Must     | QAS receives code from `release` automatically. |
| US04  | As a QA engineer, I want rollback functionality in production, so that we can recover quickly in case of failure. | Should   | Previous version can be restored automatically. |
| US05  | As a team lead, I want automatic version tagging on deploys, so that releases are traceable. | Should   | Tags like `vX.Y.Z` are created with each deploy. |

&emsp;These functional requirements define the minimum viable product (MVP) and ensure a stable and automated delivery workflow.

## 2.5 Non-functional Requirements

&emsp;The non-functional requirements define constraints and quality attributes of the system that influence user experience, performance, and maintainability.

| ID    | Requirement Description                                                           | Priority |
|-------|-------------------------------------------------------------------------------------|----------|
| NFR01 | The complete CI pipeline (build + tests) must execute in under 5 minutes.          | Must     |
| NFR02 | The `develop` and `release` branches must be protected and allow merges only via approved pull requests. | Must     |
| NFR03 | All pipeline executions must be logged and stored, enabling full traceability.     | Must     |
| NFR04 | The system must support rollback to the previous stable version in case of failure.| Should   |
| NFR05 | The environments (dev, QAS, production) must be consistent and isolated.           | Must     |

&emsp;Meeting these non-functional requirements is essential to support automation reliability, team collaboration, and operational security.

## 2.6 C4-Model

The diagram below represents the **context view** of the continuous delivery (CI/CD) system proposed for Timenow Engenharia. This view aligns with the strategy to automate the development workflow, focusing on continuous integration and delivery through Azure DevOps. The diagram identifies the main actors, the central system, and its high-level containers.

<div align="center">
  <img src="./images/business/C4 diagram.png" alt="C4 Context Diagram - CI/CD Timenow" width="80%">
  <br>
  <sub><strong>Figure 1</strong> – C4 Level 1 Diagram: Context View of the Continuous Delivery Solution with CI/CD at Timenow</sub>
</div>

### Diagram Objective

The purpose of this diagram is to illustrate **how the CI/CD system connects with its users and external systems**, highlighting the flow of information and the responsibilities of each actor involved in the software delivery process.

### External Actors

* **Developer:** Responsible for writing and pushing code to the repositories. Initial trigger for the pipelines.
* **QA Engineer:** Monitors the results of automated tests and ensures quality before deployment.
* **Product Manager:** Oversees the release of features to the QAS and Production environments.
* **Timenow Technical Team:** Supervises the process, validates the CI/CD operation, and provides technical guidance.

### Central System

* **Continuous Delivery System (CI/CD):** Represents the proposed solution, integrated with Azure DevOps, responsible for automating the build, test, and deployment stages of the application.

### System Containers

* **CI/CD Pipeline – Azure DevOps:** Central orchestrator of the automated workflow.
* **Git Repositories (Frontend and Backend):** Contain the application's source code; any commit or pull request in these repositories triggers the pipelines.
* **CI Pipeline:** Automatically executes builds, unit tests, and integration tests on every push to the `develop` branch.
* **CD Pipeline:** Performs automatic deployment to the QAS and Production environments after merges into the `release` branch.
* **Logs and Versioning:** Stores the execution history of pipelines, tags, and deployment status for traceability and rollback.

### Represented Flows

* Commits and pull requests trigger the **CI Pipeline**.
* The CI Pipeline runs tests and, if successful, triggers the **CD Pipeline**.
* The CD Pipeline deploys to the designated environments.
* Execution logs and versioning are recorded and stored.
* All involved stakeholders monitor, approve, or consume information at various stages of this flow.

### Technical Notes

* The system follows the Git Flow model (with protected `develop` and `release` branches).
* Pipelines are configured in **Azure DevOps**, with specific automation for each event (push, PR merge).
* Traceability is ensured through **automated tags** and **centralized logs**.
* The current scope focuses on automating **build and test (CI)** stages, with incremental delivery toward the CD pipeline.

## 2.7 Contextualization of Architecture

&emsp;The proposed architecture adopts a DevOps-oriented model with a CI/CD pipeline at its core. It enables automatic validation, packaging, and deployment of code from development to production, with manual gates when needed. The system prioritizes simplicity, modularity, and reliability.

&emsp;The architecture focuses on internal user journeys (developers, QA, product owners) instead of only the end-consumer. This approach ensures a scalable and maintainable delivery process, empowering the internal team to operate efficiently with minimal manual intervention.

The pipeline is divided into two stages:

- **Continuous Integration (CI)**: Code pushed to `develop` triggers automated build and tests.
- **Continuous Delivery (CD)**: Merged code in `release` triggers deploy to QAS. After approval, it is deployed to production with rollback support.

The following diagram illustrates the high-level architecture of the delivery flow.

```mermaid
flowchart TD
    A[Developer Pushes Code] --> B[CI Pipeline Triggered]
    B --> C[Build Stage]
    C --> D[Automated Tests]
    D --> E[Pull Request Validation]
    E --> F[Release Branch]
    
    F --> G[CD Pipeline Triggered]
    G --> H[Deploy to QAS]
    
    H --> I{Manual Approval?}
    I -->|Yes| J[Deploy to Production]
    J --> K[Users Receive New Version]
    J --> L[Rollback Triggered on Failure]
    L --> M[Restore Previous Version]
```

## 2.8 Service Blueprint for CI/CD Pipeline Execution

This service blueprint visualizes the complete flow of the CI/CD pipeline execution from the perspective of the Engineering Lead persona, Mariana Torres. It highlights the interactions between the user journey, frontstage (visible actions), backstage (invisible actions), and support processes that ensure the pipeline runs smoothly and reliably.

```mermaid
%%{init: {"theme": "default", "flowchart": {"curve": "linear"}} }%%
flowchart TD
    subgraph Consumer_Actions
        CA1["Mariana submits a Pull Request to the 'develop' branch"]
        CA2["Waits for automated feedback and test results"]
        CA3["Pull Request is approved and merged"]
    end

    subgraph Frontstage_Actions
        FA1["Azure DevOps displays real-time pipeline status"]
        FA2["Success/failure message shown after tests"]
        FA3["Merge button becomes active after all checks"]
    end

    subgraph Backstage_Actions
        BA1["CI pipeline is triggered automatically"]
        BA2["Build and test scripts are executed in isolated environment"]
        BA3["Test logs and coverage reports are generated"]
        BA4["Notifications sent to team via Slack/email"]
    end

    subgraph Support_Processes
        SP1["Azure DevOps agent is configured and authenticated"]
        SP2["Docker containers spin up for build/test jobs"]
        SP3["Test database is provisioned for integration tests"]
        SP4["Git repository with protected branches and approval rules"]
    end

    %% Connections between layers
    CA1 --> FA1
    FA1 --> BA1
    BA1 --> BA2
    BA2 --> BA3
    BA3 --> FA2
    FA2 --> CA2
    CA2 --> FA3
    FA3 --> CA3
    BA4 --> FA2
    SP1 --> BA1
    SP2 --> BA2
    SP3 --> BA2
    SP4 --> BA1

```

### Explanation of Blueprint Elements

**Consumer Actions:** The steps Mariana takes, including submitting the Pull Request, waiting for test results, and merging the PR once approved.

**Frontstage Actions:** Visible feedback Mariana receives through the Azure DevOps interface, such as pipeline status and merge controls.

**Backstage Actions:** Automated processes triggered behind the scenes — pipeline execution, testing, logging, and notifications.

**Support Processes:** The technical infrastructure supporting the pipeline, including Docker containers, agents, test databases, and Git rules.

The flow captures timing and sequencing of activities, showing how user actions trigger frontstage feedback, which in turn initiates backstage processes supported by robust infrastructure.

## 2.9 Conclusion of Personas, User Journey, and Service Blueprint

### Personas Summary

The blueprint centers on Mariana Torres, the Software Engineering Lead, responsible for ensuring secure, efficient, and auditable CI/CD processes. Mariana advocates for automation to reduce errors and improve deployment quality.

Supporting personas, such as Pedro Henrique Silva (Development Intern) and Rafael Almeida (QA Specialist), also interact with the pipeline but are outside the scope of this particular blueprint focused on pipeline execution.

### Subject of the Journey

The subject is the Engineering Lead (Mariana) as the primary user of the CI/CD system. She represents the internal stakeholder who initiates deployment workflows and relies on transparent feedback to maintain software quality.

### Scenario of the Journey

The journey reflects the ideal state of the CI/CD pipeline execution at Timenow:

Automation triggers immediate builds and tests on Pull Requests.

Clear, timely feedback is provided.

Merges occur only after validations pass.

While the current state may include manual steps and delays, this blueprint models the target automated process to guide implementation and improvement.

### Context of the Service Blueprint

This blueprint maps the relationships between Mariana’s actions and the technical processes that enable continuous integration and delivery. It visualizes how frontstage interfaces and backstage automations collaborate to deliver a seamless deployment experience.

The diagram highlights points of interaction, dependencies, and the supporting infrastructure, facilitating stakeholder understanding and identifying improvement areas.

### Validation

Feedback from Timenow’s technical mentors is ongoing. Initial reviews confirm that the blueprint aligns with project objectives and reflects real user workflows.

Future sprints will incorporate feedback to refine the blueprint, particularly regarding timing metrics and emotional states during pipeline failures or delays.

# 3. Configuration Management

## 3.1 Why Growing Systems Need Configuration Management

As software systems grow, they naturally become more complex — with **more features, more developers, and more environments**. Without proper organization, chaos quickly takes over: production failures become common, bugs are harder to trace, and different environments start behaving inconsistently.

In this context, it's important to recognize that software systems typically change for two main reasons:

1. **To Add or Improve Features** (Business-driven changes):
These are intentional updates — like launching new functionalities, enhancing performance, or improving the user experience — usually driven by customer needs, stakeholder demands, or market competition.

2. **To Fix Problems** (Defect-driven changes):
These are reactive adjustments — such as fixing bugs, resolving security vulnerabilities, or correcting faulty behaviors that disrupt system stability.

Because both types of change are inevitable and can introduce risk, Configuration Management (CM) becomes essential. It provides structure, control, and visibility — ensuring that every change is tracked, tested, and consistent across environments.

Now, let's explore the benefits that Configuration Management brings to this process:
### a) Consistency Across Environments

> The problem: Your app works locally but breaks in production.

As systems grow, you have multiple environments: development, staging, production — each possibly running different configurations. Each environment may have it´s own variables, database settings, or API keys.

In that context, CM ensures:

- All environments use the same configurations (as much as possible).
- Tools like Docker or Kubernetes help isolate and standardize environments.
- Infrastructure as code (e.g., Terraform) makes environments reproducible.

### b) Version Control

> The problem: Someone changed a config and didn't tell anyone. Now nothing works.

As the system grows, there are many moving parts — each must be versioned. For example, changing ``config.json``, updating the Node.js version, or altering a CI script.

In that context, CM ensures:

- Every change is tracked in version control (e.g., Git).
- You can compare changes, see who did what, and revert if needed.

### c) Traceability and Auditing

> The problem: A bug appears — but you don't know what changed or who changed it.

With a growing team and system, it's critical to know the history of every change. Otherwise, thigns like production failure due to a secret being overwritten can ang might happen.

In that context, CM ensures:

- Every config item has a history and context: who changed it, when, and why.
- This helps with debugging, accountability, and even security compliance.

### d) Reproducible Builds and Rollbacks

> The problem: You fix something and deploy — but the same bug returns next week.

In large systems, fixes often involve not just code, but also configuration (env vars, file paths, DB settings). scenarios that comprehends a build worked last week, but fails now because a dependency was updated, might become usual.

In that context, CM ensures:

- Builds are reproducible: same input → same output.
- You can roll back to any exact state — code + config + infra — if something goes wrong.

### Summary - Why Growing Systems Need Configuration Management
| **Challenge**                          | **How Configuration Management Helps**                            |
|----------------------------------------|--------------------------------------------------------------------|
| Inconsistent environments              | Standardizing and documenting environment setup                    |
| Untracked configuration changes        | Versioning everything — configs, infrastructure, secrets           |
| Lack of visibility into changes        | Providing traceability and audit logs                              |
| Deployment errors and broken builds    | Ensuring reproducibility and allowing safe rollbacks               |

## 3.2 How To: Configuration Management In Practice

Everything starts with **Configuration Items (CIs)**, in Configuration Management, a Configuration Item (CI) is any component of a system that needs to be tracked and managed to ensure the system operates correctly.

Think of a CI as: "Anything you care about versioning, changing, or restoring."

| **Category**            | **Examples**                                                        |
|------------------------|---------------------------------------------------------------------|
| Source Code            | Application code, scripts, internal libraries                      |
| Configuration Files    | `.env`, `app.config`, `docker-compose.yaml`, Kubernetes manifests  |
| Infrastructure         | Servers, cloud instances, containers, load balancers               |
| Environment Variables  | API keys, database URLs, feature flags                             |
| Documentation          | API references, architecture diagrams, onboarding manuals          |
| Build Artifacts        | Compiled binaries, Docker images, zipped release packages          |
| Scripts & Automation   | CI/CD pipeline scripts, deployment tools, testing scripts          |
| Tools & Dependencies   | Runtime versions (e.g. Node.js, Python), third-party libraries     |

Each CI — like code, configs, scripts — is stored in version control (e.g., Git). That way, teams can:

- Track changes over time (git log)
- See who changed what, and why
- Revert to previous versions if needed

When the team releases a version of the system, they package all CIs together:

- Code
- Configs
- Dependencies
- Infrastructure definitions (e.g., Terraform, Helm)

This package goes through CI/CD and is deployed in a repeatable way.

Each release has a version label (e.g., v1.2.3) that points to a specific state of all the CIs. That means:

- Deploy the exact same version in staging and production
- Reproduce a bug from v1.1.0 by checking out that version
- Roll back to a safe version if something breaks

When a team member changes a CI (e.g., updates a database schema or .env file), they:

- Open a pull request
- Get a code review
- Trigger CI tests to verify it's safe
- Deploy it through the pipeline

Configuration Items (CIs) help teams focus on the key components that must be tracked and versioned within a system's architecture — from code and infrastructure to environment settings and dependencies. **This precise tracking is essential not only for managing change but also for enabling safe and reliable rollbacks**. When something goes wrong in production, having clear visibility into the exact version of every CI allows teams to quickly restore a previous, stable state of the system. Without that, rollbacks become risky, manual, and error-prone. In this way, Configuration Management not only supports growth and agility but also acts as a safety net — ensuring that change never comes at the cost of stability.

## 3.3 Development Workflow Pattern

Maintaining a consistent pattern in branches, pull requests, commits, and workflows is a core practice of Configuration Management (CM). It ensures that every change — whether to code, infrastructure, or settings — is intentional, traceable, and controlled. Moreover, structured branches and PRs prevent accidental changes, while commit messages and tags capture the exact state of the system. This consistency also activates automated CI/CD processes that test and validate changes before they're merged. 

To ensure consistency, traceability, and ease of collaboration, the development team follows the [Git Flow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow) strategy, with a structured naming convention for branches, pull requests, and commits as part of their Configuration Management practices:

<div align="center">
  <sub>Figure X: Git Flow</sub>
  <img src="./images/configuration-management/git-flow.png" alt="Pull Request Pattern Example" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

### a) Branches
Branch names are prefixed by the type of change, followed by a short description:

``feat/short-description`` — for new features

``fix/short-description`` — for bug fixes

``hotfix/short-description`` — for urgent patches in production

This structure makes it easy to identify the purpose of each branch at a glance.

In addition to feature branches, the workflow is organized around two main branches:

- **main** — represents the production-ready version of the codebase. Only thoroughly tested and approved code is merged into this branch, often through releases.

- **develop** — serves as the integration branch for ongoing development. New features and fixes are merged here first, where they are tested together before being promoted to main.

At the start of each sprint, development begins by branching off from the dev branch. Throughout the sprint, developers create and merge ``feat/`` and ``fix/`` branches into dev, allowing continuous integration and testing.

At the end of the sprint, once the sprint backlog is completed and the code is validated, the dev branch is merged into main through a release. This final step delivers all new features and fixes to production in a controlled and traceable way, often with a corresponding release tag (e.g., ``v1.3.0``).

This approach supports iterative development, clean versioning, and reliable releases — all fundamental aspects of effective Configuration Management.

### b) Pull Requests (PRs)
Each pull request must follow a standard format for clarity and auditing:

##### Title format:

``FEAT | Short description``

``FIX | Short description``

``HOTFIX | Short description``

##### Description format:

Uses a clear changelog structure that provides transparency into the purpose and content of the change, aiding reviewers and future maintainers.

````
# :memo: Changelog

- Adds description  
- Adds xxxyyyzzz
````

<div align="center">
  <sub>Figure X: Pull Request Pattern Example</sub>
  <img src="./images/configuration-management/pull-request-pattern.jpg" alt="Pull Request Pattern Example" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

### c) Commits
Commit messages are kept concise and follow the [conventional](https://www.conventionalcommits.org/en/v1.0.0/) prefix style:

``feat: short description`` — for features

``fix: short description`` — for fixes

This makes the history readable and searchable, aligning with industry best practices.

### d) Releases

At the end of each sprint, a release is created to tag and freeze the system's current state. This ensures that the exact configuration of every item at the time of delivery is preserved and reproducible.

For example:
``v0.0.1`` - Sprint 1

This step is crucial, as it finalizes the versioning of the software and provides a reliable reference point for future deployments, debugging, or rollbacks. The team follows the [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) specification to maintain consistency and clarity in versioning.


### e) Code Review Guidelines

To ensure quality and maintainability as the project evolves, clear Code Review Guidelines must be established from the beginning. These guidelines define how peer reviews should be conducted, specifying:

Who reviews what (e.g., every pull request must be reviewed by at least one team member)

Criteria for approval, such as code readability, adherence to patterns, and alignment with architectural decisions

How to handle conflicts, including the process for resolving disagreements or blocking issues

Expected documentation, such as changelogs, test evidence, or screenshots when applicable

From early sprints (e.g., version 0.0.x), enforcing consistent code review practices helps shape a shared understanding of code quality, promotes knowledge sharing among team members, and prepares the foundation for more stable releases as the project reaches v1.0 and beyond.

## 3.4 Repositories Configuration

This section outlines how to configure branch protection and enforce pull request review policies on the `main` branch using both GitHub and Azure DevOps. These configurations help prevent unauthorized or unreviewed changes from being merged into production code.

## Commit and Push Policy (Restricting Direct Push to `main`)

### GitHub: Protecting the `main` Branch

1. Open your repository on GitHub.
2. Go to **Settings > Branches**.
3. Under **Branch protection rules**, click **Add rule**.
4. In **Branch name pattern**, type `main`.
5. Enable the following settings:
   - **Require a pull request before merging**
   - **Require status checks to pass before merging** (if CI is set up)
   - **Require linear history**
   - *(Optional)* **Include administrators**
6. Click **Create** or **Save changes**.

<div align="center">
  <sub>Figure X: Github configuration </sub>
  <img src="./images/configuration-management/first-step-github.png" alt="First step Github" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

<div align="center">
  <sub>Figure X: Github configuration </sub>
  <img src="./images/configuration-management/second-step-github.png" alt="Second step Github" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>


### Azure DevOps: Protecting the `main` Branch

1. Navigate to your project in Azure DevOps.
2. Go to **Repos > Branches**.
3. Locate the `main` branch, click the `⋮` (three dots), then select **Branch policies**.
4. Under **Policies**, enable:
   - **Require a minimum number of reviewers** (this automatically blocks direct pushes and enforces pull requests)

<div align="center">
  <sub>Figure X: Azure configuration </sub>
  <img src="./images/configuration-management/azure-config.png" alt="Azure Configuration" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

## Pull Request with Mandatory Review

### GitHub: Requiring Code Review Before Merging

1. Go to **Settings > Branches**.
2. Edit the branch protection rule for `main` (or create one if none exists).
3. Enable **Require pull request reviews before merging**.
4. Configure the options:
   - Set **Required approvals** to at least `1`
   - Enable **Dismiss stale pull request approvals when new commits are pushed**
   - *(Optional)* Enable **Require review from Code Owners**
   - *(Optional)* Restrict who can dismiss reviews
5. Save the rule.

<div align="center">
  <sub>Figure X: Github configuration </sub>
  <img src="./images/configuration-management/third-step-github.png" alt="third step Github" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

<div align="center">
  <sub>Figure X: Github configuration </sub>
  <img src="./images/configuration-management/final-step-github.png" alt="Final step Github" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>


### Azure DevOps: Requiring Review Before Merge

1. Open **Repos > Branches** and find the `main` branch.
2. Click the `⋮` and select **Branch policies**.
3. Enable the option:
   - **Require a minimum number of reviewers**  
     - Set the number (e.g., `1`)

> Note: This setting alone prevents direct pushes and enforces that all changes go through a reviewed pull request.

4. Save the policy.

Implementing branch protection and mandatory pull request reviews is a critical step toward maintaining code integrity, consistency, and collaboration in software projects. These policies help:

- **Prevent unintentional or unauthorized changes** to key branches like `main`.
- **Ensure code is reviewed by peers**, improving code quality and reducing bugs.
- **Enforce automated checks** such as tests and linters before merging.
- **Encourage accountability and traceability**, as all changes must be reviewed and approved.

By enforcing these rules through GitHub or Azure DevOps, teams can adopt a safer, more disciplined workflow that supports continuous integration and delivery (CI/CD) practices.

## 4. Metrics

The metrics selected, collected, documented, and analyzed below aim to reflect the **efficiency of the team**, **code quality**, and **operational agility** throughout the development pipeline.

### 4.1 Metrics Selection

| Metric                               | Objective                                                  |
| ------------------------------------ | ---------------------------------------------------------- |
| Average execution time               | Evaluate the efficiency of build pipelines                 |
| Build success rate                   | Monitor the reliability of continuous deliveries           |
| Bugs and vulnerabilities (SonarQube) | Track code quality and risks                               |
| Code Smells                          | Detect architectural and readability issues                |
| Lead Time                            | Measure the time between commit and deploy (*in progress*) |
| MTTR and rollback rate               | Assess recovery capability and stability (*in progress*)   |

> The selected metrics follow the four DORA (DevOps Research and Assessment) indicators, reinforcing their relevance and alignment with DevOps best practices.

### 4.2 Metrics Collection and Storage

Data was collected programmatically from two main sources:

* **Azure DevOps API** – provides build information.
* **SonarQube API** – provides static code quality metrics.

#### Collection Code Snippet:

```python
builds_url = f"https://dev.azure.com/{AZURE_ORG}/{AZURE_PROJECT}/_apis/build/builds?definitions={PIPELINE_ID}&$top=50&api-version=7.1-preview.7"
builds_response = requests.get(builds_url, auth=HTTPBasicAuth('', PAT))
builds = builds_response.json()["value"]
```

Each build is processed as follows:

```python
for build in builds:
    if build.get("startTime") and build.get("finishTime"):
        start = parser.isoparse(build["startTime"])
        end = parser.isoparse(build["finishTime"])
        durations.append((end - start).total_seconds())
```

#### Storage Strategy:

The collected metrics are wrapped using Prometheus’ `CollectorRegistry` and stored through **Pushgateway**, ensuring availability in dashboards such as **Grafana**.

### 4.3 Automated Collection

The entire collection process is automated using Python. The script performs the following steps:

1. Query the Azure DevOps API.
2. Query the SonarQube API.
3. Process and transform the data.
4. Push the data to **Prometheus Pushgateway**.

#### Metric Submission Example:

```python
Gauge("build_avg_duration_seconds", "Average build duration", registry=registry).set(avg_duration)
push_to_gateway("localhost:9091", job="azure_devops_pipeline", registry=registry)
```

> This script can be scheduled via `cronjob` or executed inside a CI YAML pipeline.

### 4.4 Metrics Documentation

Each metric is clearly documented and exposed with a technical identifier and human-readable description:

| Prometheus Name              | Description                          |
| ---------------------------- | ------------------------------------ |
| `build_avg_duration_seconds` | Average execution time of builds     |
| `build_success_rate`         | Percentage of successful builds      |
| `sonar_bugs`                 | Bugs identified by SonarQube         |
| `sonar_vulnerabilities`      | Detected security vulnerabilities    |
| `sonar_code_smells`          | Architectural and readability issues |

#### Grafana Visualization Example:

<div align="center">
  <sub>Figure X: Grafana Dashboard</sub>
  <img src="./images/metrics/Metrics.png" alt="Pull Request Pattern Example" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

| Panel                    | Visualization Style                   |
| ------------------------ | ------------------------------------- |
| Build time               | Bar chart                             |
| Bugs and vulnerabilities | Numeric panels                        |
| Build success rate       | Circular gauge with color-coded scale |

### 4.5 Metric Analysis and Usage

The collected metrics were instrumental in supporting technical decisions:

* **Build Success Rate: 31.6%**
  → Indicates instability. The team prioritized reviewing tests and pipeline sequencing.

* **Bugs: 204 / Vulnerabilities: 34**
  → Evidence of accumulated technical debt. Refactorings were scheduled.

* **Excessively long builds**
  → Specific task durations were reviewed and parallelization of steps was initiated.

# 5. Static Code Analysis Configuration

# Tools for Code Quality and Standardization in the CI/CD Workflow

This document describes the tools implemented in the `kyno-frontend` project to enforce code quality, consistency, and security. These tools are integrated into a **CI/CD (Continuous Integration and Continuous Delivery)** pipeline to automate essential verifications and promote reliable development practices.

## 5.1 Overview of Implemented Tools

To support an effective CI/CD workflow, three main tools are configured:

* **Husky** for managing Git hooks
* **lint-staged** for efficient and selective linting
* **Commitizen** for standardized commit messages

Together, they ensure that code is validated before integration, enhancing both collaboration and software quality.

<div align="center">
  <sub>Figure X: Kyno-frontend setup </sub>
  <img src="./images/ci/kyno-frontend-ci.jpg" alt="Kyno-frontend setup" width="40%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

## 5.2 Husky – Git Hook Automation

**What it does:**
Husky allows the configuration of Git hooks that run scripts at different points in the Git lifecycle (e.g., before a commit or push).

**How it works in this project:**
After initializing Husky with `npx husky-init`, the following hooks are configured:

* `**pre-commit**`: Runs linting only on staged files using lint-staged and automatically fixes formatting issues, it also run tests ensuring coverage.

<div align="center">
  <sub>Figure X: Commit fail when test failed </sub>
  <img src="./images/ci/husky-test-error.png" alt="Commit fail" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

* `**pre-push**`: The hook is configured to run the full build process to ensure that the application compiles successfully before any code is pushed to the remote repository. Although the original intention was also to run a full-project ESLint check to guarantee code quality and consistency, the development team decided to temporarily remove this step due to existing linting issues throughout the codebase.

<div align="center">
  <sub>Figure X: Pre-push Hook</sub>
  <img src="./images/ci/pre-push.png" alt="Pre-push Hook" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

* `**commit-msg**`: Validates that commit messages follow the **Conventional Commits** format. Non-compliant messages are blocked.

<div align="center">
  <sub>Figure X: Commit fail when commit msg in wrong format </sub>
  <img src="./images/ci/commit-msg-error.png" alt="Commit fail" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

## 5.3 lint-staged – Targeted Code Quality Checks

**What it does:**
lint-staged ensures that only staged (recently modified) files are linted before a commit.

**How it works:**
Integrated into Husky's `pre-commit` hook, lint-staged selectively runs **ESLint** or **Prettier** only on `.ts` or `.js` files that have been staged for commit.

<div align="center">
  <sub>Figure X: Functional List-staged </sub>
  <img src="./images/ci/husky-eslint-error.png" alt="Functional List-staged" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

## 5.4 Commitizen – Standardizing Commit Messages

**What it does:**
Commitizen helps developers write commit messages that follow a consistent structure, often based on the **Conventional Commits** specification.

**How it works:**
With the command `npx cz`, Commitizen presents the developer with an interactive prompt. The responses are then transformed into a properly formatted commit message.

<div align="center">
  <sub>Figure X: Functional Commitizen </sub>
  <img src="./images/ci/commitizen.png" alt="Functional Commitizen" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

## 5.5 Workflow Example: From Code to CI/CD

To better understand how the tools interact, consider the following scenario:

1. A developer modifies some source files.
2. When `git commit` is executed, Husky runs the `pre-commit` hook.
3. lint-staged lints only the staged files and formats them if necessary.
4. If all checks pass, Commitizen prompts the developer to write a standardized commit message.
5. When code is pushed, the `pre-push` hook verifies the entire codebase.
6. In the CI/CD pipeline, clean commits and consistent formatting support automated builds, versioning, and deployment.

<div align="center">
  <sub>Figure X: Azure Pipeline Config </sub>
  <img src="./images/ci/pipeline-azure.png" alt="Azure Pipeline Config " width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

## Summary of Benefits

By integrating Husky, lint-staged, Prettier, and Commitizen, the `kyno-frontend` project benefits from:

* **Reliability**: Only validated code enters the repository.
* **Consistency**: All developers follow the same rules and message formats.
* **Productivity**: Developers spend less time fixing formatting issues or interpreting unclear commit histories.
* **Scalability**: The workflow is suitable for both small and large teams.

# 6. Automated Testing and Its Role in the CI/CD Pipeline

Automated testing is a fundamental practice in modern software engineering. It ensures that newly developed features do not break existing functionality, facilitates the early detection of errors, and promotes reliability in the software delivery process.

When incorporated into a CI/CD (Continuous Integration and Continuous Delivery) pipeline, automated tests serve as a safeguard mechanism. They enhance code quality, reduce the likelihood of regression, and enable development teams to deliver software more frequently and with greater confidence.

## 6.1 Purpose of Tests in CI/CD

The integration of testing into the CI/CD pipeline aims to ensure that:

* All code changes undergo automated validation before being merged into the main codebase.
* Failures are identified and reported immediately, allowing for rapid resolution.
* Code quality is preserved even in collaborative environments with multiple developers contributing simultaneously.

By incorporating automated tests into each stage of delivery, the pipeline acts as an active gatekeeper, preventing unstable or defective code from advancing through the deployment process.

## 6.2 Types of Tests Applied

The most commonly applied types of automated tests in a CI/CD pipeline include:

* **Unit Tests**: Focus on verifying the correctness of individual functions or components in isolation.
* **Integration Tests**: Assess the interaction between multiple units or modules within the system.
* **End-to-End (E2E) Tests**: Simulate user behavior across the application to validate system-wide functionality.

Depending on the maturity of the system and testing strategy adopted, one or more of these types may be employed at various stages of the CI/CD lifecycle.

### 6.2.1 Unit Tests

This project includes a comprehensive suite of unit tests implemented to ensure the correctness, stability, and maintainability of the frontend application. The tests were developed using the **Jest** testing framework, a widely adopted tool in the JavaScript and TypeScript ecosystem due to its robust feature set, including zero-config setup, snapshot testing, mocking utilities, and efficient test execution performance.

### Tools and Technologies Used

* **Jest**: Main test runner and assertion library, chosen for its simplicity, built-in mocking capabilities, and strong ecosystem integration.
* **axios-mock-adapter**: Used to simulate HTTP requests made through the `axios` library. This enables isolated testing of service functions that rely on external APIs without needing actual network communication.
* **MSW (Mock Service Worker)**: In specific cases, MSW was used to intercept and mock network requests at the service worker level. This provides realistic testing of request/response flows and is particularly effective for frontend integration testing.
* **jest-html-reporters**: A plugin that automatically generates detailed and human-readable HTML reports after test execution. This report includes metadata such as test duration, status, and test file grouping, making it easier to share and analyze test results with stakeholders.

### Importance of Unit Testing

Unit testing is a crucial practice in modern software development. It allows for the early detection of bugs and regressions, encourages better design and architecture by promoting modularity, and provides a safety net for refactoring. Well-structured unit tests serve as living documentation of the system's expected behavior, which is especially valuable in collaborative or long-term projects.

By writing unit tests, we ensure that individual units of the application—such as service functions, utility methods, and layout logic—work as intended in isolation, regardless of changes to external dependencies or the overall application state.

### Coverage and Structure

A total of 19 test suites were implemented, encompassing 83 individual unit tests. These tests were systematically distributed across the core modules of the application, ensuring comprehensive validation of both business logic and utility functions. The following image provides a visual representation of the structured results:

<div align="center"> <sub>Figure X: HTML Report of Unit Tests Executed via Azure Pipeline</sub><br> <img src="./images/unit_tests_html.png" alt="Unit tests: Screenshot of test-report-html" width="80%" style="display: block; margin: 0 auto;"> <sup>Source: Prepared by the authors</sup> </div>

The complete test report is available at: src/tests/test-report-html.

Each suite targets a specific service or helper module, as detailed below:

* **promptsService** – Verifies creation, editing, deletion, liking, and listing of prompts.
* **chatService** – Tests functionalities such as chat creation, message sending, chat retrieval, and deletion.
* **contractsServices** – Covers contract lifecycle operations including creation, fetching, updating, deletion, and file downloads.
* **projectService** – Validates all project-related operations including CRUD actions, member management, and access control.
* **Authentication helpers** – Includes tests for retrieving and decoding tokens from localStorage or sessionStorage, and evaluating token expiration.
* **UI Utilities** – Includes layout configuration, HTML attribute updates, and accessibility color contrast checks.
* **Parsing helpers** – Validates utility functions such as `parseJwt` to decode token payloads safely and correctly.

### Test Execution Results

All test suites were executed using the command line interface provided by Jest. The execution began on June 13th, 2025, at 08:38:04. The outcome of the test run was as follows:

* **Suites Executed**: 19
* **Suites Passed**: 19
* **Suites Failed**: 0
* **Tests Executed**: 83
* **Tests Passed**: 83
* **Tests Failed**: 0
* **Tests Pending or Skipped**: 0

This result indicates **100% success rate** for all current unit tests.

### HTML Test Report

An HTML report was generated upon completion of the test execution using the `jest-html-reporters` plugin. The report includes:

* Grouping by test file and feature
* Execution time for each test
* Pass/fail indicators
* Timestamp of test execution
* Full test names and descriptions for traceability

This report serves as both a QA artifact and a communication tool with non-developer stakeholders (e.g., QA teams, product owners), providing visibility into test coverage and system reliability.

### Conclusion

The current test suite demonstrates a mature and well-maintained codebase. All critical functionalities are covered by automated unit tests, ensuring a stable development workflow and high confidence in code changes. This testing strategy will also simplify future refactoring and feature additions, reducing the risk of introducing bugs or breaking existing features.

Maintaining and expanding this test suite over time is a key strategy for preserving software quality, and it should remain a priority as the project evolves.

## 6.3 Test Strategy and Suggestions for Implementation

Although automated testing is not yet implemented across the project repositories, a structured strategy can be adopted to progressively introduce test coverage in a scalable and maintainable way. The following roadmap outlines suggested actions and corresponding test types suitable for different layers of the application.

### 6.3.1 Suggested Test Strategy by Layer

| Layer                                | Type of Test       | Description                                                                 |
| ------------------------------------ | ------------------ | --------------------------------------------------------------------------- |
| **Utility Functions (`utils/`)**     | Unit Tests         | Test pure functions with defined inputs and expected outputs.               |
| **React Components (`components/`)** | Unit & Integration | Validate rendered output, props handling, and event-driven behavior.        |
| **Pages and Views (`pages/`)**       | Integration Tests  | Test composition of multiple components and their interaction logic.        |
| **API Services (`services/`)**       | Integration & Mock | Validate API calls and responses using mocked endpoints or fixtures.        |
| **State Management**                 | Unit & Integration | Validate reducers, actions, and state transitions where applicable.         |
| **User Flows**                       | End-to-End (E2E)   | Simulate real user behavior across multiple views using tools like Cypress. |

### 6.3.2 Tooling Suggestions

* **Testing Library (React Testing Library)**: for unit and integration tests of React components.
* **Jest**: the core test runner and assertion library used across the codebase.
* **Mock Service Worker (MSW)**: to simulate API responses in both tests and development.
* **Cypress**: for writing robust E2E tests that simulate user interactions in the browser.

### 6.3.3 Recommended First Steps

1. **Establish a test baseline**: create one working test file per major folder (`components`, `pages`, `utils`) as a reference.
2. **Introduce `jest.config.js`** with appropriate path mappings and setup.
3. **Add tests to critical logic paths** such as authentication, form validation, or API requests.
4. **Integrate tests into the pipeline** to prevent regressions before merging or deploying changes.

This structured and incremental approach allows the team to build confidence in the codebase while maintaining agility. Starting with isolated unit tests and progressively introducing integration and E2E tests ensures that coverage grows sustainably without introducing overhead or unnecessary complexity in the early stages.

## 6.4 Benefits of Integration with CI/CD

The integration of automated tests into the CI/CD pipeline offers several key advantages:

* **Reliability of delivery**: Every change is subject to verification before deployment.
* **Prevention of regressions**: Existing functionality remains intact across iterations.
* **Immediate feedback**: Errors are detected early in the development process.
* **Standardization of quality**: Consistent enforcement of coding and behavioral standards.
* **Scalability**: Larger teams can collaborate with reduced risk of code conflicts or degradation.

These benefits collectively contribute to a more efficient, controlled, and predictable software development lifecycle.


# 7. CI - Continuos Integration Pipeline 

A CI pipeline is an automated workflow that validates code changes through a series of predefined stages, such as build, test, and analysis, each time code is pushed to a shared repository. Technically, it operates on isolated environments—commonly Ubuntu-based virtual machines—where scripts are executed to ensure software quality and integration stability. This process accelerates feedback, minimizes integration issues, and supports modern DevOps practices.

<div align="center">
  <sub>Figure X: Azure CI Pipeline</sub>
  <img src="./images/ci/full-ci-pipeline.jpeg" alt="Azure Pipeline (CI)" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

Now let´s take a look in each stage!

## 7.1 Static Code Analysis with SonarQube

SonarQube is an open-source platform used to continuously inspect the quality of source code by performing static code analysis. Integrated into a CI pipeline, it allows development teams to detect bugs, vulnerabilities, code smells, and technical debt early in the development lifecycle—before code reaches production.

<div align="center">
  <sub>Figure X: Sonar Qube UI</sub>
  <img src="./images/ci/sonar-ui.jpeg" alt="Sonar Qube" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

[SonarQube](https://www.sonarsource.com/products/sonarqube/) supports multiple programming languages and integrates seamlessly with most CI tools (e.g., GitHub Actions, GitLab CI, Azure DevOps). When triggered during the pipeline execution, SonarQube scans the codebase using predefined quality profiles, measuring code against a set of rules and standards. It then generates detailed reports, including:

- Maintainability metrics (e.g., duplicated code, complexity),
- Reliability (e.g., potential bugs),
- Security vulnerabilities and hotspots,
- Code coverage through test integration.

<div align="center">
  <sub>Figure X: Vulnerability Detail - Sonar Qube</sub>
  <img src="./images/ci/reliability-detail.png" alt="Vulnerability Detail - Sonar Qube" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

> The displayed SonarQube page presents a detailed report of a static code analysis issue identified in the `source.py` file of the *Kyno Backend* project. The specific problem highlighted is the presence of an unexpected named argument `user` in a function definition, which violates rule `python:S930`—a rule ensuring that the number and names of arguments passed to a function match its declared parameters. This issue is classified under the **Reliability** quality dimension and is associated with the clean code attribute “Intentionality | Not logical,” indicating a potential flaw in logic or clarity. The interface shows the exact location of the issue within the code (line 11) and provides visual cues (red markers) for related execution points. SonarQube also estimates the time to resolve the problem as 10 minutes. Additionally, the interface allows team members to interact with the issue through options such as assignment, workflow status, and extended analysis via tabs like *“Where is the issue?”* and *“Activity.”* This visualization exemplifies SonarQube’s capacity to identify and contextualize quality violations, facilitating continuous improvement in software maintainability and robustness.


Now, pay attention at the `azure-pipelines.yml` file, that is what configures Sonar in the CI pipeline:

```yml
  - stage: SonarQube
    displayName: SonarQube analysis
    condition: eq(variables['Build.SourceBranch'], 'refs/heads/master')
    jobs:
    - job: SonarQube
      displayName: SonarQube
      pool:
        vmImage: ubuntu-latest
      steps:
      - task: SonarQubePrepare@5
        inputs:
          SonarQube: 'SonarQubeConnection'
          scannerMode: 'CLI'
          configMode: 'manual'
          cliProjectKey: '$(SONAR_PROJECT_KEY)'
          cliSources: '.'

      - task: SonarQubeAnalyze@5
        displayName: Run Sonar Analysis

      - task: SonarQubePublish@5
        inputs:
          pollingTimeoutSec: '300'
```

In our CI pipeline, the **SonarQube scanner** is executed as one of the key stages, responsible for performing static code analysis during every integration cycle. The results of the scan are then sent to a SonarQube server for processing and visualization.

### Security and Governance

To allow secure communication between the CI pipeline and the SonarQube server, a **Service Connection** is configured within the Azure DevOps interface. This connection stores authentication credentials (such as the SonarQube token) and server URL, allowing the pipeline to transmit scan results without exposing secrets in the codebase.

In the Azure UI, the process includes:

* Navigating to **Project Settings > Service Connections**.
* Creating a new connection of type **SonarQube**.
* Providing the **server URL** (either local or remote) and a valid **authentication token**.
* Referencing this service connection within the pipeline job using its identifier.

### Recommended vs. Implemented Scenario

The recommended configuration involves hosting **SonarQube on a remote virtual machine**, accessible to all contributors via a static IP or internal DNS address. This setup promotes centralization, persistent data storage, and team-wide access to code quality dashboards across branches and projects.

However, due to resource limitations and lack of available Azure credits, our implementation relied on an alternative approach. We hosted **SonarQube locally on a developer machine** (Downloading the Community Sonar image UI by DockerHUb) and exposed it to the internet using **Ngrok**, a tunneling tool that creates a secure and temporary public URL pointing to a local server. This URL was then used in the Azure service connection configuration.

Although this solution introduces some instability—such as rotating URLs and session dependencies—it enabled functional integration and scan visualization without requiring additional infrastructure.

> Observation 1: This version of SonarQube analyzes only the main branch, whereas the ideal setup would scan every branch through the pipeline before merging.

> Observation 2: SonarQube also supports the integration of test coverage metrics, enabling teams to visualize which parts of the codebase are exercised by automated tests and to identify untested or high-risk areas. Although this feature is not currently enabled in our implementation, we strongly recommend its future integration. Incorporating test coverage reports would significantly enhance transparency regarding the effectiveness of the test suite and enable the definition of minimum coverage thresholds as a prerequisite for passing through the pipeline.

## 7.2 Security Scanning with Snyk

[Snyk](https://snyk.io/pt-BR/) is a developer-centric security platform designed to identify and remediate known vulnerabilities in open-source dependencies. Within our CI pipeline, it serves as a critical layer of defense by scanning the dependency tree defined in our project’s ``poetry.lock`` file and highlighting issues based on public vulnerability databases, including the CVE and NVD repositories. (KYNO-BACKEND IMPLEMENTED!)

Snyk performs automated security checks by scanning project dependencies and identifying known vulnerabilities, misconfigurations, and license risks. Each vulnerability is classified according to the **CVSS (Common Vulnerability Scoring System)**:

| Severity Level | CVSS Score Range | Description                                                                                               |
| -------------- | ---------------- | --------------------------------------------------------------------------------------------------------- |
| **Critical**   | 9.0 – 10.0       | Vulnerabilities that allow remote code execution or full system compromise. Immediate action is required. |
| **High**       | 7.0 – 8.9        | Significant impact vulnerabilities that may lead to data leaks or privilege escalation.                   |
| **Medium**     | 4.0 – 6.9        | Issues with limited exploitability or partial impact. Often context-dependent.                            |
| **Low**        | 0.1 – 3.9        | Minor issues, often informational, with low exploit potential.                                            |


It can be implemented directly on IDEs: Beyond its use in CI, Snyk also offers **Snyk Code**, a feature that enables **real-time static analysis** directly within the developer's IDE (e.g., VS Code or IntelliJ). It detects vulnerabilities such as **SQL injection**, **XSS**, **command injection**, and **hardcoded credentials** as the code is written. This developer-time feedback enhances secure coding practices and reduces security debt early in the lifecycle.

> For instance, if a developer writes a line like `cursor.execute("SELECT * FROM users WHERE email = '" + user_input + "'")`, Snyk Code would immediately flag this as a potential SQL injection and recommend safer alternatives like parameterized queries.

<div align="center">
  <sub>Figure X: Snyk Extention (VS Code)</sub>
  <img src="./images/ci/snyk-vs-ext.jpeg" alt="Snyk Extention (VS Code)" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

It can also be monitored in the Snyk site:

<div align="center">
  <sub>Figure X: Snyk UI</sub>
  <img src="./images/ci/snyk-ui.jpeg" alt="Snyk UI" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

Or even directly in the CLI:

<div align="center">
  <sub>Figure X: Snyk CLI</sub>
  <img src="./images/ci/snyk-cli.jpeg" alt="Snyk CLI" width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

In our Azure DevOps pipeline, Snyk is configured as a dedicated stage named SecurityScan. This stage executes a series of steps within an Ubuntu-based virtual machine:

```yml
- stage: SecurityScan
  displayName: Snyk Security Scan
  jobs:
  - job: SnykScan
    displayName: Run Snyk test
    pool:
      vmImage: ubuntu-latest
    steps:
    - script: |
        curl -Lo snyk https://static.snyk.io/cli/latest/snyk-linux
        chmod +x snyk
        sudo mv snyk /usr/local/bin/
      displayName: Install Snyk CLI

    - script: |
        pip install poetry
        poetry install --no-root
      displayName: Install dependencies with Poetry

    - script: |
        snyk test --file=poetry.lock --package-manager=poetry --severity-threshold=high || echo "⚠️ Vulnerabilidades encontradas, mas não bloqueando o pipeline."
      env:
        SNYK_TOKEN: $(SNYK_TOKEN)
      displayName: Snyk test (non-blocking)

    - script: |
        snyk monitor --file=poetry.lock --package-manager=poetry --org=00298e73-ce2b-4b47-80cb-43a8b4566446
      env:
        SNYK_TOKEN: $(SNYK_TOKEN)
      displayName: Snyk monitor
```
### Key Aspects of the Implementation

* **Installation**: The CLI is downloaded and installed directly using `curl`, ensuring the latest version is used at each pipeline execution.
* **Dependency Management**: Dependencies are installed using `Poetry`, a tool tailored for Python dependency resolution and environment management.
* **Non-blocking Scan**: The `snyk test` command is executed with a fallback (`|| echo`) to avoid pipeline failure. This means vulnerabilities are logged, but do not interrupt the CI process—useful during early integration stages.
* **Monitoring**: The `snyk monitor` command registers the project with Snyk’s platform for continuous monitoring and alerting over time.

### Security and Governance

Authentication is managed using a **secure environment variable** (`SNYK_TOKEN`) stored in Azure’s pipeline secrets. This approach ensures that credentials are not hardcoded and can be rotated without code changes.

Snyk complements tools like SonarQube by targeting **external package security**, enabling the team to maintain visibility not only into code quality but also into the vulnerability landscape of third-party components.

## 7.3 Automated Tests in the CI Pipeline

Automated testing is a fundamental practice in Continuous Integration (CI), ensuring that code changes do not compromise existing functionality. Tests are executed as part of the pipeline to detect regressions, verify expected behaviors, and promote software reliability across iterations.

### 7.3.1 Role of Tests in CI

Tests are run after dependencies are installed and before any build or deployment processes. They serve as a gatekeeper, preventing unstable code from moving forward. By halting the pipeline on test failures, developers receive immediate feedback and can address issues early.

The CI pipeline may incorporate different types of tests:

* **Unit Tests**: Validate the correctness of individual functions or components in isolation.
* **Integration Tests**: Verify that different modules or services interact correctly.
* **End-to-End (E2E) Tests**: Simulate real-world usage scenarios from the user's perspective.

Each layer contributes to a robust quality assurance strategy.

### 7.3.2 Implementation in the Pipeline

In our project, test automation is handled through a dedicated `Tests` stage in the pipeline. The configuration below illustrates the steps executed using an Ubuntu-based environment and the `pytest` framework:

```yaml
- stage: Tests
  displayName: Run Tests
  jobs:
  - job: Pytest
    displayName: Run Pytest
    pool:
      vmImage: ubuntu-latest
    steps:
    - script: |
        pip install poetry
        poetry install --no-root
      displayName: Install dependencies with Poetry

    - script: |
        poetry run pytest tests/test_basic.py
      displayName: Run unit tests with Pytest
```

This implementation installs project dependencies with `Poetry` and then runs unit tests defined in the `tests/test_basic.py` file using `pytest`. This basic test structure can be expanded to cover integration and system-level tests as the codebase evolves.

### 7.3.3 Importance and Recommendation

Automated testing is not merely a defensive practice but a driver of code confidence, team collaboration, and continuous delivery readiness. It enables fast detection of errors, supports clean architecture decisions, and documents expected behaviors.

> For these reasons, we **strongly recommend that the Kyno development team formalizes a testing strategy**, ensuring coverage at multiple levels (unit, integration, and E2E) and integrating it into every pipeline execution. This will support code scalability, facilitate onboarding, and ensure long-term project sustainability.

## 7.4 Build Process in the CI Pipeline

The **build stage** in a Continuous Integration (CI) pipeline is responsible for transforming validated source code into a deployable artifact. In containerized applications, this typically means producing a **Docker image** that encapsulates the application code, dependencies, runtime, and environment configuration in a portable and versioned unit.

### 7.4.1 Role in the Pipeline

In our project, the build stage ensures that the application is containerized consistently across environments. This approach guarantees that the code runs identically in development, staging, and production, significantly reducing the “it works on my machine” problem.

### 7.4.2 Implementation with Docker in Azure Pipelines

The pipeline uses the **`Docker@2`** task to build an image from the `Dockerfile` located at the root of the project directory. The configuration is as follows:

```yaml
- stage: Build
  displayName: Build image
  jobs:
  - job: Build
    displayName: Build
    pool:
      vmImage: ubuntu-latest
    steps:
    - task: Docker@2
      displayName: Build an image
      inputs:
        command: build
        dockerfile: '$(Build.SourcesDirectory)/Dockerfile'
        tags: |
          $(tag)
```

This stage retrieves the source code, locates the `Dockerfile`, and executes a Docker build command. The resulting image is tagged with a dynamic variable `$(tag)`—typically tied to the commit hash, build number, or release version—facilitating traceability and version control in deployment pipelines.
                       

# 8. CD Pipeline

## 8. Continuous Deployment (CD) Pipeline

A Continuous Deployment (CD) Pipeline is an automated process that enables software changes to be validated and deployed seamlessly across environments—typically from development to staging and production. It builds upon Continuous Integration (CI) by automating the delivery and release process once code changes pass testing and verification.

The key goals of a CD pipeline are to:

* **Accelerate delivery** of new features and fixes
* **Reduce human error** through automation
* **Ensure consistent and reliable deployments**
* **Improve collaboration** between development and operations (DevOps)

A CD pipeline promotes rapid iteration while maintaining system stability and performance.

### Example: Azure DevOps CD Pipeline (.yml)

In Azure DevOps, CD pipelines are defined using YAML. Below is a simplified example that builds and deploys a Node.js application to Azure App Service:

```yaml
trigger:
  branches:
    include:
      - main

stages:
  - stage: Build
    jobs:
      - job: BuildApp
        steps:
          - task: NodeTool@0
            inputs:
              versionSpec: '16.x'
          - script: npm install
          - script: npm run build

  - stage: Deploy
    dependsOn: Build
    condition: succeeded()
    jobs:
      - job: DeployApp
        steps:
          - task: AzureWebApp@1
            inputs:
              azureSubscription: '<your-azure-service-connection>'
              appName: '<your-app-service-name>'
              package: '$(System.DefaultWorkingDirectory)/**/build.zip'
```

This pipeline:

* Triggers on pushes to the `main` branch
* Installs dependencies and builds the project
* Deploys the build output to Azure

## 8.1 Deployment Strategies

Choosing the right deployment strategy is crucial for reliability and risk mitigation. Common strategies include:

* **Straight Deployment**: The new version replaces the old one instantly. Fast but potentially risky.

* **Blue-Green Deployment**: Two identical environments are maintained—one live (blue) and one idle (green). Traffic is switched to the green environment after testing.

* **Canary Release**: The new version is rolled out incrementally to a subset of users. Traffic is gradually shifted based on stability metrics.

* **Rolling Update**: Application instances are updated one at a time (or in batches) to minimize downtime. Common in containerized environments like Kubernetes.

Each strategy balances risk, complexity, and user impact.

### 8.1.1 Blue-Green Deployment

**Blue-Green Deployment** is a release management strategy that involves maintaining two identical production environments: one active (referred to as *blue*) and one idle or staged (referred to as *green*). The *blue* environment serves live user traffic, while the *green* environment is used to deploy and validate a new version of the application.

Once the new version is fully deployed and validated in the *green* environment (e.g., through smoke tests, automated tests, or manual QA), traffic is redirected from *blue* to *green*. This switch can be made instantly using a load balancer or DNS routing. In the event of failure, the system can revert to the previous version by routing traffic back to the *blue* environment, minimizing downtime.

<div align="center">
  <sub>Figure X: Blue Green Deploy </sub>
  <img src="./images/cd/blue_green.png" alt="Blue Green Deploy " width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

#### Advantages

* Enables **zero-downtime deployments** by switching traffic between environments.
* Facilitates **instant rollback** in case of production issues.
* Allows validation in a **production-identical environment**.

#### Disadvantages

* Requires **duplicated infrastructure**, which may increase operational costs.
* Managing **stateful applications and databases** across both environments can be complex.
* Involves **additional orchestration and routing logic** (e.g., load balancers, deployment slots).

#### Common Use Cases

* Mission-critical systems requiring high availability.
* Applications with strict service-level agreements (SLAs).
* Scenarios where rollback speed is a priority.

#### Related Technologies

* **Azure App Service Deployment Slots**
* **Amazon EC2 / Elastic Beanstalk**
* **NGINX or HAProxy with route switching**
* **Kubernetes clusters or namespaces for parallel environments**

### 8.1.2 Canary Release

A **Canary Release** is a progressive deployment strategy in which a new version of a software application is incrementally rolled out to a small subset of users. Initially, a small percentage of the traffic (e.g., 1–5%) is routed to the new version, while the majority continues to interact with the current version.

This limited exposure allows engineering teams to monitor real-world behavior, gather metrics (e.g., error rates, latency, performance), and validate stability before gradually increasing the rollout. If any anomalies or regressions are observed, the rollout can be paused or reversed, limiting the impact.

The name originates from the historical use of canaries in coal mines to detect toxic gases—serving as an early warning system.

<div align="center">
  <sub>Figure X: Canary Release </sub>
  <img src="./images/cd/canary.png" alt="Canary Release " width="100%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

#### Advantages

* Reduces **risk of widespread failure** by limiting exposure.
* Enables **real-user validation** in a live environment.
* Provides **flexible rollout control** (pause, scale, or rollback based on metrics).

#### Disadvantages

* Requires a **robust observability infrastructure** for real-time decision-making.
* May involve **complex routing logic** or **feature flag management**.
* Database schema changes must be **backward-compatible** to allow safe rollback.

#### Common Use Cases

* Software-as-a-Service (SaaS) platforms with large user bases.
* Feature experimentation, A/B testing, or staged rollouts.
* Continuous delivery pipelines in mature DevOps environments.

#### Common Technologies

* **Service Meshes**: Istio, Linkerd for traffic shifting.
* **Ingress Controllers**: NGINX with weighted routing support.
* **Cloud Load Balancers**: Azure Front Door, AWS App Mesh.
* **Feature Management Tools**: LaunchDarkly, Unleash, Azure App Configuration.

#### Configuration Example (Kubernetes)

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: app-canary-ingress
  annotations:
    nginx.ingress.kubernetes.io/canary: "true"
    nginx.ingress.kubernetes.io/canary-weight: "10"
spec:
  rules:
    - host: example.com
      http:
        paths:
          - path: /
            backend:
              service:
                name: app-canary-service
                port:
                  number: 80
```


## 8.2 Infrastructure Considerations

A successful CD pipeline depends on a well-prepared infrastructure. Key components include:

### 1. **Environment Management**

* Separate environments for **development**, **staging**, and **production**
* Controlled access and automated promotion between stages

### 2. **Infrastructure as Code (IaC)**

Use tools like:

* **Terraform**, **Bicep**, or **ARM Templates** for Azure
* Enables version-controlled, replicable infrastructure setup

### 3. **Monitoring and Observability**

Post-deployment validation should include:

* **Application logging** (e.g., Azure Monitor, ELK Stack)
* **Performance metrics** (e.g., Prometheus, Application Insights)
* **Real-time alerting** (e.g., Sentry, Grafana)

### 4. **Security and Governance**

* **Secrets management** (e.g., Azure Key Vault)
* **Security scanning** (e.g., Snyk, SonarQube)
* **Role-based access control** to protect critical environments

### 8.3 Post-Deployment SRE and Security Strategies

This report outlines best-practice strategies for Site Reliability Engineering (SRE) and security in the post-deployment phase of our Python-based ChatGPT-integrated chat application (deployed via Azure DevOps).  It focuses on conceptual principles rather than tool-specific details.  In production, our automated Azure DevOps pipeline delivers each release, and an observability platform like Dynatrace can provide rich telemetry – but the guidance here is generic SRE/security theory.

#### Monitoring and Observability

Robust monitoring and observability are critical after deployment.  **Monitoring** means collecting and displaying real-time quantitative data (e.g. request counts, error counts, response times) from the running service.  Observability adds the ability to trace requests across components and analyze logs and events.  The classic “four golden signals” of monitoring are **latency, traffic, errors, and saturation**.  In practice we should instrument the chat service and its dependencies to capture these and other user-facing metrics (e.g. API response times, throughput, queue depths, CPU/memory usage).  Dashboards should visualize these metrics, and alerting should notify on abnormal trends that exceed defined thresholds.  End-to-end (black‑box) checks – e.g. synthetic chat interactions – complement internal (white‑box) metrics.  In short, we must observe both system internals and user-level behavior.  A mature observability platform (such as Dynatrace) can automatically gather these signals (service requests, database calls, traces) and correlate them, but fundamentally the team must ensure every customer-relevant function is measured.  Well-designed dashboards and logs make incidents easier to detect and diagnose.

#### Incident Response Planning

A clear incident response plan is essential. Preparation starts with setting up **alerting on user‑impacting issues** (e.g. elevated error rates or latency spikes on key chat endpoints) rather than on obscure internal counters.  Alerts should be **timely, actionable, and based on SLO/SLA criteria**.  For example, triggering alerts when the chat response time SLO is breached ensures we catch issues that matter to users.

The on‑call team must be trained and equipped before any incident.  This includes having **up-to-date runbooks or playbooks** with step-by-step debugging and mitigation instructions.  Regular practice (e.g. simulation drills or “game days”) helps keep the team ready.  During an incident, roles should be clearly assigned (e.g. an Incident Commander, a Communications Lead, and a Technical Lead) to coordinate efforts and maintain orderly control.  Communication is as important as technical fixes: stakeholders and users should be kept informed of impact, workarounds, and status in a timely, non‑technical manner.  After recovery, conduct a **blameless postmortem**: analyze the root causes, document what happened, and identify fixes to prevent recurrence.  Learning from incidents and updating processes or code (based on those lessons) closes the loop and continuously improves system reliability.

#### SLIs, SLOs, and SLAs

Defining **Service Level Indicators (SLIs)**, **Objectives (SLOs)**, and **Agreements (SLAs)** brings clarity to reliability goals.  An SLI is a precise metric of user experience – for example, API request latency, error rate, or throughput.  An SLO is a target or range for an SLI (e.g. “99% of chat API requests complete within 200 ms”).  SLAs are formal (often contractual) agreements that incorporate SLOs, usually with defined remedies if targets are missed.  In practice, we choose SLIs that reflect what users care about (e.g. message delivery latency, successful response rate) and set SLOs that balance user expectations against realistic engineering effort.  Monitoring systems should continuously measure these SLIs and alert when the SLO is violated.  Maintaining an SLO-driven approach means that deployment changes are guided by their impact on user-facing metrics: if an update causes SLO breaches, it should be rolled back or fixed to avoid SLA penalties.  In sum, SLIs/SLOs create a feedback loop tying system health to business objectives.

#### Logging and Audit Trails

Comprehensive logging and auditing are fundamental for both operations and security.  All services should emit structured logs of key events (user requests, errors, security checks, etc.) and these should be centralized (e.g. in a log-aggregation system) for query and analysis.  **Audit logs** are special chronological records capturing *who* did *what*, *when*, and *what the outcome was*.  For example, every user login, permission change, or transaction alteration should be logged with user identity and timestamp.  Audit trails enable forensics and compliance evidence: they are explicitly valuable in identifying suspicious activity or tracing the sequence of actions during a breach.  From an SRE perspective, logs also aid troubleshooting normal outages by showing unexpected errors or state changes.  Best practices include: never log secrets or passwords in plaintext, retain logs according to policy, and protect logs against tampering.  Incident response often begins by inspecting these logs to reconstruct what went wrong.  In regulated contexts, logs are also proof of adherence to controls (see Compliance section).

#### Threat Modeling and Attack Surface

Security requires understanding and minimizing the system’s attack surface.  Threat modeling should be an ongoing activity even after deployment.  It involves mapping out all entry points (APIs, ports, message queues, third-party integrations, data stores, etc.) through which an attacker might gain access or exfiltrate data.  By modeling the flow of data through the application, the team identifies what can go wrong and what vulnerabilities to prioritize.  Attack surface analysis then drives mitigation: reinforcing authentication, authorization, input validation, and encryption on each exposed boundary.  Importantly, any change to the system (new features, dependencies, or configuration changes) should trigger a re-evaluation of threats.  In practice, this means periodically reviewing and updating the threat model and keeping an eye out for newly disclosed vulnerabilities in used libraries.  Security monitoring (e.g. unusual API call patterns, scanning alerts) should feed back into the threat model.  In short, treat security as a continuous risk-management process: “treating threats continually” rather than a one‑time checklist.

#### Access Control and Secrets Management

Strict access control is critical in production.  The principle of **least privilege** must be enforced: each service or user should have only the permissions absolutely needed to perform its tasks.  For example, application components should use roles or managed identities with narrowly scoped rights to databases or APIs.  High-privilege actions (e.g. changing configurations) should require special roles and multi-factor authorization.  All access (successful or failed) should be logged for audit.

Secret handling deserves particular care.  **Secrets (passwords, API keys, credentials, certificates)** must never be hardcoded or checked into source code.  Instead, use a secure vault or key store (e.g. Azure Key Vault) that stores secrets encrypted at rest.  Applications retrieve secrets at runtime via secure channels or environment injection, so the secret material is never in plain view.  Secrets should be rotated regularly and upon any suspicion of compromise.  Access to each secret should be tightly controlled by RBAC (role-based access control) so that only authorized processes can request it.  In summary, apply least-privilege and strong controls around all credentials, and integrate secret retrieval into the deployment pipeline so they remain secure and manageable.

#### Deployment Validation and Rollback Strategy

Even with automated CI/CD, each deployment must be validated before fully rolling out.  This means automated **post-deployment smoke tests** (health checks, basic chat API queries, etc.) and close monitoring of key metrics immediately after release.  The preferred strategy is to deploy gradually – for example, via a **canary release** – and compare the new version’s behavior against the control version.  A canary deployment puts the change into a small subset of production traffic, as a real-world test.  By analyzing metrics and logs from the canary (e.g. error rates, latency, memory usage), we can detect problems at low risk.  If the canary version violates any SLOs or shows anomalies, the deployment should be halted and rolled back.  The rollback process must be automated in the pipeline: ideally the deployment pipeline can quickly switch back to the last-known-good version (e.g. by re-pointing load balancers or re-deploying the previous build).  This ensures a fast recovery from faulty releases.  In practice, the exact rollout cadence depends on release frequency (short canaries for daily deploys, longer for weekly deploys).  The key is: validate first, move slowly, and be ready to reverse if any critical issue is detected.

#### Compliance Verification

Finally, ensure the running system remains compliant with any applicable regulations and standards (data privacy laws, security frameworks, etc.).  This involves ongoing **verification of controls**.  For example, if the application handles personal data, confirm that data is encrypted in transit and at rest, that access logs are preserved for the required duration, and that user data is handled per policy.  Regular audits or automated compliance scans can check configurations (e.g. network ACLs, encryption settings) against policy rules.  Importantly, audit logs generated by the system provide evidence of compliance: they show that security policies and procedures were followed.  Standards like ISO 27001 or SOC 2 explicitly require proving that logging, change control, and access controls are in place.  In practice, maintain up-to-date documentation of security controls and use checklists or compliance-as-code tools to validate them routinely.  In summary, treat compliance as a continuous requirement – regularly review security settings and log outputs to demonstrate that the system adheres to all relevant standards.
                        
# 9. Design System 

## 9.1 Introduction

A **Design System** is more than a visual style guide. It is a structured set of design, development, and collaboration standards that ensures consistency, scalability, and maintainability across products and teams. It unifies how decisions are made, how elements are reused, and how quality is enforced — whether visually or through code.

In this project, which is fully backend-oriented and built upon tools like **SonarQube**, we apply the principles of a design system to our development process, code conventions, communication standards, and quality assurance workflows. The result is a system of patterns and agreements that ensures aligned, efficient collaboration.

## 9.2 DesignOps vs DevOps

While **DevOps** is focused on automating delivery pipelines and ensuring operational efficiency, **DesignOps** aims to structure and scale design practices — including decision-making, documentation, naming conventions, and team communication.

| Concept      | Focus                          | Our Application                                      |
|--------------|-------------------------------|------------------------------------------------------|
| **DevOps**   | Delivery and infrastructure    | CI/CD pipelines, SonarQube validation, release flow  |
| **DesignOps**| Team/process consistency       | Naming, PR standards, changelogs, metric governance  |

Although we don’t have a user-facing interface, we embraced DesignOps to ensure **clarity, reproducibility, and developer experience** in our internal process.

## 9.3 Internal Team Conventions

### 9.3.1 Branch Naming

- `feat/short-description`  
- `fix/short-description`  
- `hotfix/short-description`

### 9.3.2 Pull Requests

**Title format**  
- `FEAT | Short description`  
- `FIX | Short description`  
- `HOTFIX | Short description`

**Description template**
```yaml
:memo: Changelog

- Adds short explanation
- Fixes bug related to XYZ
```

### 9.3.3 Commits

- `feat: short description`  
- `fix: short description`

We follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) to enforce traceability and semantic versioning.

### 9.3.4 Releases

At the end of each sprint, we:

- Generate a semantic version tag (e.g. `v1.2.0`)
- Compile a changelog with numbered pull requests (e.g. `#12`, `#17`)
- Ensure traceable, tested code delivery

## 9.4 Code Quality as Design Standard

While design systems in frontend deal with spacing and typography, our backend design system deals with **consistency, cleanliness, and predictability** in the codebase.

To enforce this, we use **SonarQube** daily to measure:

- Code duplication  
- Unit test coverage  
- Cyclomatic complexity  
- Maintainability index  
- Vulnerabilities and bugs

These metrics are our **design tokens** for clean, scalable architecture.

## 9.5 Reference: `sonar-ui-common` by SonarSource

To ground our approach in a real design system, we analyzed [`sonar-ui-common`](https://github.com/SonarSource/sonar-ui-common), the internal component library built by SonarSource for SonarQube and SonarCloud.

### Key aspects of this system:

- **Componentization**: Shared modular UI elements  
- **Design tokens**: Centralized styles via SCSS  
- **Theming**: Light/dark mode support  
- **i18n-ready**: Hooks for global interfaces  
- **Developer experience**: Documented, testable, reusable

Even though our project lacks a UI, `sonar-ui-common` shows how a robust design system can scale backend/frontend alignment through structure and reuse.


## 9.6 SonarQube Dashboards

To reinforce our backend-oriented Design System, we incorporated visual dashboards from SonarQube — a tool that plays a central role in maintaining code quality and enforcing standards. These charts act as **visual artifacts** of backend design decisions, just like typography scales or spacing tokens would in a UI system. Each chart encodes technical debt, consistency, risk, and coverage into **visual patterns** that support governance, scalability, and team alignment.

### 9.6.1 Duplications Overview

<div align="center">
  <sub>Figure X: SonarQube - Duplications</sub>
  <img src="./images/business/Duplications.jpg" alt="Dashboard" width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

This bubble chart visualizes duplicated code blocks across the codebase. The X-axis represents the size of the file in lines of code, while the Y-axis shows how many of those lines are duplicated. The size of each bubble indicates the number of duplicate blocks found within that file.

The clustering of large bubbles in the upper-right quadrant signals an alarming concentration of duplicated logic in relatively large files. This compromises maintainability and increases the likelihood of inconsistencies, especially when changes are made to one duplicate but not others.

From a DesignOps perspective, this violates the **DRY principle (Don't Repeat Yourself)** — a foundational design law. Repetition in code is analogous to duplicating the same component in a UI kit with slightly different spacing or color: it bloats the system and introduces confusion over which instance is the "source of truth."

### 9.6.2 Coverage Overview

<div align="center">
  <sub>Figure X: SonarQube - Coverage</sub>
  <img src="./images/business/Coverage.jpg" alt="Dashboard" width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

This chart maps **code coverage (Y-axis)** against **cyclomatic complexity (X-axis)**, with bubble size representing the number of uncovered lines.

The visual reveals that most files, regardless of complexity, exhibit close to 0% test coverage. Some files with high complexity and large uncovered bubbles pose an especially high risk — these are the logic-heavy, decision-dense parts of the system that remain untested.

In DesignOps terms, these are like components with complex states or conditional renderings that lack proper documentation or usage examples. Testing is to backend systems what design specs are to UIs: a blueprint for predictable, scalable use.


### 9.6.3 Maintainability Overview

<div align="center">
  <sub>Figure X: SonarQube - Maintainability</sub>
  <img src="./images/business/Maintainability.jpg" alt="Dashboard" width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

This chart measures **technical debt (Y-axis)** against **lines of code (X-axis)**, with bubble color indicating maintainability rating (A to E) and size reflecting the number of code smells.

The presence of multiple green bubbles near the top of the Y-axis is counterintuitive — indicating that even files rated "A" may still accumulate significant debt in terms of hours required to refactor. Color provides one layer of information, but bubble position and size contextualize it.

Design-wise, this reflects how a system may seem visually aligned but hide usability flaws or performance inconsistencies. It reinforces the need for **multi-dimensional metrics** when evaluating quality.


### 9.6.4 Security Overview

<div align="center">
  <sub>Figure X: SonarQube - Security</sub>
  <img src="./images/business/Security.jpg" alt="Dashboard" width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

This chart plots **security remediation effort (Y-axis)** against **lines of code (X-axis)**, with bubble color indicating severity (A to E) and size representing the number of known vulnerabilities.

The presence of a large orange bubble near the 30-minute mark signifies a major vulnerability that could potentially compromise system integrity.

In a UI system, this would be akin to a broken authentication pattern or inconsistent input validation — functional weaknesses that reduce user trust. In backend design, these issues degrade system reliability and introduce operational risk.


### 9.6.5 Risk Overview

<div align="center">
  <sub>Figure X: SonarQube - Risk</sub>
  <img src="./images/business/Risk.jpg" alt="Dashboard" width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

This chart combines **coverage (Y-axis)** and **technical debt (X-axis)**, with bubble color indicating the worst of the **Security or Reliability ratings** and size representing the number of lines of code.

Many files are clustered with high debt and low coverage — signaling weak spots in architecture. The far-right orange bubble represents a critical risk, likely demanding rework.

This is equivalent to a core UI component used everywhere that has a broken hover state or misaligned structure: high exposure, high impact. This chart visualizes the need for **design governance in backend systems**.


### 9.6.6 Reliability Overview

<div align="center">
  <sub>Figure X: SonarQube - Reliability</sub>
  <img src="./images/business/Reliability.jpg" alt="Dashboard" width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

This visualization maps **reliability remediation effort (Y-axis)** against **lines of code (X-axis)**, with color showing reliability rating and size indicating bug count.

The presence of red and yellow bubbles in the upper-middle area indicates that some files are particularly buggy and time-consuming to fix. These are often legacy or rushed parts of the codebase.

Reliability in DesignOps means predictable behavior under real conditions. Inconsistencies, unexpected states, and patchy refactoring are signs of poor design hygiene — whether in code or in UI.


## 9.7 Conclusion

This backend-focused design system prioritizes **clarity, standardization, and continuous improvement**. Instead of buttons and typography, our tokens are commit messages, SonarQube metrics, and changelog practices.

**DesignOps here isn't about pixels — it's about patterns.** Patterns in code, in workflow, in metric analysis. These are what allow teams to scale with safety and confidence.

# 10.0 Service Catalog with Backstage
# Service Catalog with Backstage

Backstage is an open-source developer platform created by Spotify, designed to unify tools, services, and documentation into a single interface for engineering teams. In environments with multiple microservices, repositories, and pipelines, it becomes essential for visibility, standardization, and automation. In this project, Backstage was adopted as the service catalog component of a CI/CD solution based on Azure DevOps, Azure Kubernetes Service (AKS), observability via Grafana and Azure Monitor, and containerized infrastructure with Docker.

---

# 11.0 Impact Measurement - REACH Framework

In this section, we reflect on the impact of implementing DesignOps practices in our project with Timenow. Since our solution is focused entirely on backend development and continuous delivery, we adopted DesignOps not in the visual or UI sense, but in the structural and procedural foundation of our workflow.

The goal was to ensure consistency, predictability, and traceability across the software lifecycle, even without a graphical interface. To evaluate the impact of DesignOps, we applied the REACH framework, which examines five key dimensions: Results, Efficiency, Ability, Clarity, and Health. Each dimension was critically assessed based on our experience throughout the project.

## R — Results

<div align="center">
  <sub>Figure X: Reach Framework</sub> 
  <img src="./images/business/R.jpg" alt="REACH" width="80%" style="display: block; margin: 0 auto;"> 
  <sup>Source: Prepared by the authors</sup>
</div>

We examined whether the DesignOps implementation has helped us deliver better outcomes and meet project objectives.

The DesignOps practices helped us achieve important milestones such as automating CI/CD stages and integrating feedback mechanisms. We monitored predefined indicators since the beginning and observed perceived improvements in both delivery efficiency and internal stakeholder satisfaction. Feedback from Timenow confirmed alignment with expectations. These results were discussed in sprint reviews, supporting clear and shared goals among team members.

## E — Efficiency

<div align="center">
  <sub>Figure X: Reach Framework</sub> 
  <img src="./images/business/E.jpg" alt="REACH" width="80%" style="display: block; margin: 0 auto;"> 
  <sup>Source: Prepared by the authors</sup>
</div>

This dimension evaluates whether we’re focusing our time and energy on high-value tasks.

We identified time losses in repetitive manual tasks such as non-automated validations. Gaps between design and development created inefficiencies, especially when requirements were not clearly defined. These misalignments resulted in rework. As we refined our backlog and definitions, task durations became more predictable. However, improving flow clarity remains an opportunity for greater efficiency.

## A — Ability

<div align="center">
  <sub>Figure X: Reach Framework</sub> 
  <img src="./images/business/A.jpg" alt="REACH" width="80%" style="display: block; margin: 0 auto;"> 
  <sup>Source: Prepared by the authors</sup>
</div>

We assessed if the team had the necessary capabilities and resources to perform well.

The team was well-organized with agile routines and clear templates (e.g., Git Flow, pull request templates). These helped avoid overload and support even task distribution. Tools like Trello and daily syncs ensured alignment. While the team showed a solid pace and balanced workload, some technical complexity—especially during learning stages—tested our capacity. Even so, we maintained sustainable delivery without significant bottlenecks.

## C — Clarity

<div align="center">
  <sub>Figure X: Reach Framework</sub> 
  <img src="./images/business/C.jpg" alt="REACH" width="80%" style="display: block; margin: 0 auto;"> 
  <sup>Source: Prepared by the authors</sup>
</div>

This refers to how well everyone understands their roles, responsibilities, and how design contributes to the project.

Sprint planning was effective in clarifying priorities, but precision on what qualifies as "done" varied. Role ownership emerged naturally but could benefit from clearer formalization to avoid blind spots. Documentation and integration of metrics in the CI/CD pipeline sometimes generated confusion. A recurring alignment space (e.g., a fixed async update channel) could enhance transparency and reduce friction.

## H — Health

<div align="center">
  <sub>Figure X: Reach Framework</sub> 
  <img src="./images/business/H.jpg" alt="REACH" width="80%" style="display: block; margin: 0 auto;"> 
  <sup>Source: Prepared by the authors</sup>
</div>


We analyzed the human side of DesignOps: team well-being, motivation, and psychological safety.

Overall, the environment was collaborative and well-structured, with phases divided to balance the load. However, during more complex or shifting technical deliveries, the pace could intensify. While feedback was present, it was more occasional than systematic. There’s room to encourage micro-feedback rituals and celebrate milestones more actively. Despite some stress signs, the team felt comfortable proposing ideas and pushing changes—though a clearer validation structure would help retain valuable suggestions.

## Conclusion

The application of the REACH framework revealed that DesignOps, even in a backend-focused project, played a key role in improving our delivery flow, team alignment, and overall satisfaction. While we still have areas to improve—especially in reducing manual work and increasing clarity around expectations—the foundation we built through standardized processes brought consistency and reduced cognitive load.

Measuring impact in a backend project with no interface can be abstract, but using frameworks like REACH made our evaluation tangible. By combining DevOps practices with DesignOps thinking, we improved not just how we build software, but how we collaborate and grow as a team.

## 12.0 Project Files and Access

The Backstage setup generated during implementation is available as a regular directory within the project repository under:

```
docs/catalogo-servicos/backstage-setup/
```

This folder contains the generated app from the `@backstage/create-app` CLI, with all custom configurations, plugin integrations, and test scripts. Due to version control restrictions, a `.zip` archive was not used. Instead, the full setup is available in raw folder format, making it easier to update and inspect within Git.

To recreate the folder manually:

```bash
npx @backstage/create-app
cd my-app
# Apply configurations, plugins, and testing
mv my-app ../docs/catalogo-servicos/backstage-setup
```

> ⚠️ Make sure no secret tokens or credentials are included when committing files to version control.

---

## What is Backstage?

Backstage is a modular Node.js application based on plugins that centralizes:

* System, API, component, and repository cataloging
* Integrated technical documentation via TechDocs
* CI/CD pipeline visualization and traceability
* Dashboards and observability via third-party integrations (Grafana, Kubernetes)
* Service templates and automated onboarding workflows

The Backstage architecture follows a layered structure:

| Layer         | Key Components                                                          |
| ------------- | ----------------------------------------------------------------------- |
| Frontend      | React + Material UI, structured around customizable plugins             |
| Backend       | Node.js + Express with authentication, catalog, and integration plugins |
| Storage       | Supports SQLite, PostgreSQL, or external API integrations               |
| Documentation | Markdown + mkdocs with automatic rendering (TechDocs)                   |

---

## Installation and Setup

Backstage was installed and tested locally using Docker and is available for reproduction in the `backstage-setup` folder.

### Setup Steps

### Example Screenshot of the Created File

<div align="center">
  <sub>Figure X: SonarQube - Reliability</sub>
  <img src="./images/example_catalog.png" alt="Dashboard" width="80%" style="display: block; margin: 0 auto;">
  <sup>Source: Prepared by the authors</sup>
</div>

1. **Project creation**

   ```bash
   npx @backstage/create-app
   cd my-app
   yarn install
   yarn dev
   ```

2. **Docker container for local testing**

   ```dockerfile
   FROM node:18
   WORKDIR /app
   COPY . .
   RUN yarn install && yarn tsc
   CMD ["yarn", "start"]
   ```

   The container exposes the app at `http://localhost:3000`.

3. **Installed and configured plugins**

| Plugin               | Purpose                                                         |
| -------------------- | --------------------------------------------------------------- |
| Azure DevOps         | View organization repositories and pipeline executions          |
| Kubernetes           | Monitor pod status, namespaces, workloads in AKS                |
| Grafana              | Display embedded dashboards inside the Backstage UI             |
| TechDocs             | Render Markdown documentation with mkdocs integration           |
| Catalog & Scaffolder | Register components and automate service creation via templates |

4. **Component Catalog Setup**

Each service repository contains a `catalog-info.yaml` file that defines the metadata and is used by Backstage to recognize the Azure DevOps repositories and establish the integration.

```yaml
apiVersion: backstage.io/v1alpha1
kind: Component
metadata:
  name: user-service
  description: User authentication service
  annotations:
    azure.com/project-name: my-azure-project
spec:
  type: service
  lifecycle: production
  owner: team-a
  providesApis:
    - user-auth-api
```

> The presence of `annotations.azure.com/project-name` (or similar) enables direct connection and visibility into Azure DevOps projects within Backstage. This file, when committed in the corresponding Azure DevOps repository, is what enables Backstage to discover and catalog the component.

5. **Azure DevOps Integration**

Using the official plugin and the following configuration in `app-config.yaml`:

```yaml
azure:
  devops:
    host: dev.azure.com
    token: ${AZURE_TOKEN}
    organization: my-org
    projects:
      - backend-project
      - frontend-project
```

---

## Role in the Project

Backstage was integrated into the overall DevOps ecosystem, providing a centralized interface for services, pipelines, metrics, and documentation.

| Objective                     | Benefit                                                               |
| ----------------------------- | --------------------------------------------------------------------- |
| Centralized service knowledge | Repositories, APIs, and services are indexed in a single location     |
| CI/CD pipeline visibility     | Real-time and historical views of builds via Azure DevOps integration |
| Deployment traceability       | Version metadata linked to services through catalog annotations       |
| Continuous documentation      | TechDocs used as the single source of truth (mkdocs-based)            |
| Integrated observability      | Grafana dashboards rendered directly inside Backstage                 |
| Scalable service templates    | Scaffolded service creation ensures standardization and onboarding    |

---

## Architecture Diagram with Backstage

*Insert image here: architecture-diagram.png*

```plaintext
+------------------+         +---------------------+            +----------------+
| Development Team | -----> | Azure DevOps (CI/CD)|  ------>   | Azure Container|
| (Git Commit)     |         |   + Pipelines       |  Build     | Registry       |
+------------------+         +---------------------+  Docker    +----------------+
                                  |                          
                                  v                          
                          +------------------+               
                          | Azure Key Vault  |                
                          +------------------+                
                                  |                          
                                  v                          
+------------------------+  +---------------------+     +--------------------+
| Backstage (Service Hub)|<-| Azure Kubernetes    | --> | Observability Stack |
| + Azure DevOps plugin  |  | + Services          |     | (Monitor + Grafana) |
| + Grafana plugin       |  +---------------------+     +--------------------+
| + TechDocs integration |                                         ^
+------------------------+                                         |
                                                                  |
                                                           +---------------+
                                                           | Azure Monitor |
                                                           +---------------+
```

---

## Final Remarks

The adoption of Backstage marked a turning point in software asset governance for the project. More than a visual portal, it established a structural foundation for:

* Real-time monitoring of the software delivery lifecycle
* Transparent, autonomous engineering practices aligned with DevOps
* Easier onboarding and service discovery

By leveraging the service catalog model, components were clearly described, documented, and versioned—empowering automation and consistent workflows.

### Recommended Future Enhancements

* Integrate with Azure Active Directory (AAD) for identity-based access control
* Apply RBAC policies per plugin or entity group
* Enable catalog auto-refresh using Git/Azure webhooks
* Evolve scaffolder templates to include ready-to-use CI/CD configurations

The provided `backstage-setup/` folder and setup instructions ensure long-term reproducibility and onboarding efficiency. The Backstage catalog stands as a central pillar for service governance and visibility within the DevOps strategy.

