# Configuration Management

#### Instructions and Procedures for Change Management in Information Technology services and assets within the scope of {Grupo 2}.

Version 0.0.1

## Summary

- [1. Objectives of Configuration Management](#1-objectives-of-configuration-management)
- [2. Definitions Architecture](#2-definitions)
- [3. Types of Changes](#3-types-of-changes)


## Version History

| **Revision Date** | **Version** | **Description of Changes**                | **Responsible**     |
|-------------------|-------------|-------------------------------------------|---------------------|
| 2025-05-01        | v0.0.1      | Initial version created                   | Kaiane Souza   |


## 1. Objectives of Configuration Management

The primary objective of Configuration Management (CM) is to establish structured processes for identifying, organizing, and controlling the components of a software system throughout its lifecycle. As software systems evolve in complexity—incorporating multiple developers, environments, and interdependent components—CM plays a critical role in maintaining system integrity and reliability.

The specific objectives of Configuration Management include:

- **Ensuring Environment Consistency**  
  To eliminate discrepancies between development, testing, and production environments by maintaining standardized and version-controlled configurations.

- **Tracking and Controlling Changes**  
  To systematically record and manage modifications to source code, configuration files, infrastructure, and other critical assets, ensuring transparency and traceability.

- **Supporting Reproducible Builds and Rollbacks**  
  To enable the reliable reconstruction of specific system versions, facilitating safe rollbacks in the event of deployment failures or regressions.

- **Providing Auditability and Compliance**  
  To support internal governance and external regulatory requirements through comprehensive documentation of system states and change histories.

- **Fostering Team Collaboration and Standardization**  
  To promote efficient collaboration by defining clear conventions, workflows, and review protocols, thereby reducing ambiguity and improving development quality.

Through these objectives, Configuration Management provides a disciplined approach to managing change, reducing risk, and enhancing the quality and stability of software systems over time.


## 2. Definitions

| **Term**                                | **Definition**                                                                                                                                                  |
|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Impact Analysis**                     | Enables the identification of critical business processes and the potential damage or loss that a change may cause to the organization.                         |
| **Change Advisory Board (CAB)**         | A group of individuals who meet to assess, prioritize, and authorize changes. The board typically holds regular meetings to manage current and upcoming changes. It is composed of representatives from all IT areas and, optionally, business units, as determined by the Change Manager. |
| **Emergency Change Advisory Board (ECAB)** | A subset of the CAB, composed of at least three members, responsible for reviewing and authorizing urgent or emergency changes.                                |
| **Deploy**                              | The implementation or alteration of components associated with a system.                                                                                        |
| **Impact**                              | Indicates the extent of damage or disruption caused by an incident or service request. Impact assessment criteria are defined in the Classification Matrix section of this document. |
| **Change**                              | The addition, modification, or removal of Configuration Items.                                                                                                   |
| **Emergency Change**                    | A change that must be implemented urgently due to the severity of a business incident or regulatory requirement.                                                |
| **Priority**                            | The order in which change requests are to be handled, based on their impact on the business and the urgency of implementation.                                 |
| **Change Request (CR)**                 | A formal record containing details of the Configuration Items to be affected and the nature of those changes.                                                   |
| **Post-Implementation Review (PIR)**    | A review process to evaluate whether a change has achieved its intended objectives.                                                                             |
| **New or Modified Services**            | Requests involving changes that alter the scope, infrastructure, or characteristics of services—such as the removal of services, deactivation of clients, or structural changes initiated by IT. |
| **Status**                              | Indicates the current position of a change request within its defined workflow lifecycle.                                                                       |
| **Urgency**                             | Reflects how quickly a change request needs to be addressed in order to minimize business disruption.                                                           |
Great! Here's a well-structured and formal section for the **third topic** of your Configuration Management document, focusing on the **Types of Changes**:

## 3. Types of Changes

In Configuration Management, changes are categorized to ensure they are managed with the appropriate level of rigor, urgency, and oversight. This classification supports risk assessment, impact analysis, and efficient resource allocation. The main types of changes are as follows:

### 3.1 Standard Change
A Standard Change is a low-risk, pre-authorized change that follows a well-established procedure. These changes are routine, predictable, and have a proven history of success. They do not require individual review or approval by the Change Advisory Board (CAB).

Examples:  
- Updating antivirus software  
- Restarting a service  
- Deploying code with automated CI/CD pipelines under predefined conditions

### 3.2 Normal Change
A Normal Change is any change that is not pre-approved and must go through the formal change management process. This includes risk assessment, impact analysis, approval by the CAB, and post-implementation review when necessary. Normal changes are planned and usually associated with new features, infrastructure modifications, or service improvements.

Examples:  
- Upgrading a database version  
- Modifying firewall rules  
- Deploying a new application module

### 3.3 Emergency Change
An Emergency Change is a change that must be implemented immediately due to a critical incident, system failure, or urgent business/legal requirement. These changes are reviewed and authorized by the Emergency Change Advisory Board (ECAB), a subset of the CAB, and typically require a retrospective review after implementation.

Examples:  
- Fixing a critical security vulnerability  
- Restoring a downed production service  
- Applying urgent patches due to regulatory compliance

By classifying changes into these categories, organizations can streamline their change approval workflows, reduce unnecessary delays, and maintain system stability while still responding quickly to business needs.

### 3.4 Corrective vs. Enhancement Changes
Changes can be categorized based on their objective: either corrective, to resolve problems, or enhancement, to improve or extend system capabilities. This classification supports better prioritization and risk assessment

| **Type of Change**       | **Definition**                                                                      | **Examples**                                                  |
|--------------------------|--------------------------------------------------------------------------------------|---------------------------------------------------------------|
| **Corrective Change**    | Aimed at resolving existing defects, errors, or vulnerabilities in the system.       | - Fixing a login failure<br>- Patching a security flaw<br>- Restoring a failed service |
| **Enhancement Change**   | Introduces new functionality or improves existing features, performance, or design. | - Adding a new user role<br>- Improving page load speed<br>- Updating the user interface |


