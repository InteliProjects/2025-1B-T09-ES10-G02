# Continuous Integration Report

## Part 1: Git Flow and Pull Requests

### 1. Introduction

This document outlines the project's versioning and integration workflow, focusing on best practices for Git Flow, commit message conventions, and the use of Pull Requests with code reviews. All these measures are aligned with Configuration Management guidelines and the automation of the CI/CD pipeline.

## 2. Technical Importance of the Continuous Integration Pipeline and Branch Protection

Modern software delivery depends on automated Continuous Integration (CI) pipelines and strict branch protection policies to ensure quality, security, and compliance. This section presents the technical rationale and best practices behind these mechanisms.

### 2.1 Continuous Integration Pipeline: Ensuring Quality and Consistency

* **Immutable Build Environment**: The pipeline encapsulates the build environment (OS, dependencies, tools) in reproducible containers. Each run uses the same configuration, avoiding the "it works on my machine" problem.
* **Automated Verification Steps**:

  * **Dependency Installation and Caching**: Uses caching for dependencies (npm, Maven, NuGet) to ensure faster and more deterministic builds.
  * **Static Analysis and Linting**: Tools like ESLint and SonarQube enforce coding standards, prevent vulnerabilities, and maintain code health.
  * **Unit and Integration Tests**: Tests are executed in isolated jobs with configured coverage thresholds to fail the pipeline in case of regression.
* **Artifact Generation and Traceability**:

  * **Artifact Versioning**: Docker images and binaries are tagged with the commit SHA, build number, and semantic version.
  * **Secure Artifact Storage**: Published to registries with role-based access control.
* **Deployment Gates and Approvals**:

  * **Environment Segmentation**: Pipelines include multiple stages (build → QA → Production) with manual validations between stages.
  * **Rollback Strategy**: In case of failure, the last known stable artifact is automatically redeployed.

<div align="center">
  <img src="./images/ci/ci-build.jpeg" alt="CI Build Process" width="80%">
  <br>
  <sub>Figure 1: Continuous Integration Build Overview</sub>
</div>

**Figure 1** shows the main pipeline stages: from code checkout to parallel test execution and artifact publication. Highlights include:

* **Code Checkout**: shallow clone with `depth=1` for performance.
* **Parallel Test Execution**: reduces total build time.
* **Artifact Packaging**: with versioned Docker images.
* **Metric Emission**: coverage, execution time, and success rates are sent to dashboards.

Additionally:

* **Security Scanning**: Trivy or OWASP Dependency-Check for vulnerabilities.
* **Performance Testing**: automated benchmarks that fail the build on regression.

### 2.2 Branch Protection: Enforcing Process Discipline

* **Enabled Protection Policies**:

  * **Mandatory Pull Request Review**: configurable minimum number of reviewers.

<div align="center">
  <img src="./images/ci/protected.jpeg" alt="Branch Protection Policies" width="80%">
  <br>
  <sub>Figure 2: Branch Protection Workflow</sub>
</div>

* **Mandatory Checks Execution**: tests, builds, and lint must pass before merging.
* **Prohibition of Force Push and History Rewrite**: ensures a clean and auditable history.
* **Granular Permission Control**:

  * **Access Roles**: admins, contributors, and readers with distinct permissions.
  * **Scoped Identities**: service connections with minimal required privileges.
* **Compliance and Auditing**:

  * **Immutable Logs**: every pipeline run and branch change is recorded.
  * **Policy as Code**: configurations versioned via YAML or Terraform and automatically applied.

**Figure 2** shows the enforcement of these rules: reviewers, work item linkage, required builds, and automated validations before merge.

### 2.2.1 Configured Protection Rules

**For the `develop` branch**:

* 2 required reviewers for approval
* CI build must pass with tests and lint
* PR must be linked to a work item
* All comments must be resolved
* Squash merge required

**For the `release` branch**:

* 3 reviewers (including senior engineer and QA)
* CD pipeline must pass
* PR author cannot approve
* `vX.Y.Z` tags are protected
* Contributions must come from internal branches (no forks)

```yaml
policies:
  - type: build
    branch: refs/heads/develop
    settings:
      minimumApproverCount: 2
      requireLinkedWorkItems: true
      allowSelfApproval: false
      builderId: 42
      resetOnSourcePush: true
```

```bash
az repos policy create \
  --repository MyRepo --branch develop \
  --blocking true --minimum-approver-count 2 \
  --creator-vote-counts false --reset-on-source-push true \
  --build-definition-id 42
```

## Part 2: CI/CD, Testing and Static Analysis

### 1. CI Pipeline

The project's Continuous Integration (CI) pipeline consists of the following steps:

* **Repository Checkout** (shallow clone)
* **Dependency Installation with Cache**
* **Linting Execution** using ESLint and Prettier
* **Execution of Unit and Integration Tests**
* **Test Coverage** with failure if below threshold
* **Static Code Analysis** with SonarQube

<div align="center">
  <img src="./images/ci/ci-build.jpeg" alt="CI Build Process" width="80%">
  <br>
  <sub>Figure 1: Continuous Integration Build Overview</sub>
</div>

### 2. Tools and Benefits

| Tool            | Function                     | Benefits                                       |
| --------------- | ---------------------------- | ---------------------------------------------- |
| Husky           | Executes local Git hooks     | Prevents incorrect commits and pushes          |
| lint-staged     | Lints only staged files      | Efficient linting process                      |
| Commitizen      | Standardizes commit messages | Clean history and automated changelog          |
| ESLint/Prettier | Code linting and formatting  | Clean, readable, and standardized code         |
| SonarQube       | Static code analysis         | Detects security issues and code quality flaws |

### 3. Visual Evidence

* Screenshot of error log when trying to commit with an invalid message (Husky hook)
* Screenshot of a Pull Request with enabled status check validations
* SonarQube dashboard with coverage and code smell metrics

### 4. Configuration Management

All project settings are tracked as versioned **Configuration Items (CIs)** linked to sprints:

| Type           | Examples                               |
| -------------- | -------------------------------------- |
| Source Code    | `index.ts`, `App.tsx`                  |
| Configuration  | `.env`, `vite.config.ts`, `Dockerfile` |
| Pipeline       | `azure-pipelines.yml`, build scripts   |
| Infrastructure | Terraform files, Helm Charts           |

All items are versioned with semantic control (`v1.0.0`, `v1.1.0`, etc.), facilitating environment replication and rollback.