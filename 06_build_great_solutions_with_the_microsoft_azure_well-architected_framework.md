# Learning Path: Build great solutions with the Microsoft Azure Well-Architected Framework

Source: https://learn.microsoft.com/en-us/training/paths/azure-well-architected-framework/

## Table of Contents

- [Module (1/6): Introduction to the Microsoft Azure Well-Architected Framework](#module-16-introduction-to-the-microsoft-azure-well-architected-framework)
  - [Unit (1/3): Introduction](#unit-13-introduction)
  - [Unit (2/3): Azure Well-Architected Framework pillars](#unit-23-azure-well-architected-framework-pillars)
  - [Unit (3/3): Summary](#unit-33-summary)
- [Module (2/6): Microsoft Azure Well-Architected Framework - Reliability](#module-26-microsoft-azure-well-architected-framework---reliability)
  - [Unit (1/7): Introduction](#unit-17-introduction)
  - [Unit (2/7): Design for business requirements](#unit-27-design-for-business-requirements)
  - [Unit (3/7): Design for resilience](#unit-37-design-for-resilience)
  - [Unit (4/7): Design for recovery](#unit-47-design-for-recovery)
  - [Unit (5/7): Design for operations](#unit-57-design-for-operations)
  - [Unit (6/7): Keep it simple](#unit-67-keep-it-simple)
  - [Unit (7/7): Summary](#unit-77-summary)
- [Module (3/6): Microsoft Azure Well-Architected Framework - Security](#module-36-microsoft-azure-well-architected-framework---security)
  - [Unit (1/7): Introduction](#unit-17-introduction)
  - [Unit (2/7): Plan your security readiness](#unit-27-plan-your-security-readiness)
  - [Unit (3/7): Design to protect confidentiality](#unit-37-design-to-protect-confidentiality)
  - [Unit (4/7): Design to protect integrity](#unit-47-design-to-protect-integrity)
  - [Unit (5/7): Design to protect availability](#unit-57-design-to-protect-availability)
  - [Unit (6/7): Sustain and evolve your security posture](#unit-67-sustain-and-evolve-your-security-posture)
  - [Unit (7/7): Summary](#unit-77-summary)
- [Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization](#module-46-microsoft-azure-well-architected-framework---cost-optimization)
  - [Unit (1/7): Introduction](#unit-17-introduction)
  - [Unit (2/7): Develop cost-management discipline](#unit-27-develop-cost-management-discipline)
  - [Unit (3/7): Design with a cost-efficiency mindset](#unit-37-design-with-a-cost-efficiency-mindset)
  - [Unit (4/7): Design for usage optimization](#unit-47-design-for-usage-optimization)
  - [Unit (5/7): Design for rate optimization](#unit-57-design-for-rate-optimization)
  - [Unit (6/7): Monitor and optimize over time](#unit-67-monitor-and-optimize-over-time)
  - [Unit (7/7): Summary](#unit-77-summary)
- [Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence](#module-56-microsoft-azure-well-architected-framework---operational-excellence)
  - [Unit (1/7): Introduction](#unit-17-introduction)
  - [Unit (2/7): Embrace DevOps culture](#unit-27-embrace-devops-culture)
  - [Unit (3/7): Establish development standards](#unit-37-establish-development-standards)
  - [Unit (4/7): Evolve operations with observability](#unit-47-evolve-operations-with-observability)
  - [Unit (5/7): Automate for efficiency](#unit-57-automate-for-efficiency)
  - [Unit (6/7): Adopt safe deployment practices](#unit-67-adopt-safe-deployment-practices)
  - [Unit (7/7): Summary](#unit-77-summary)
- [Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency](#module-66-microsoft-azure-well-architected-framework---performance-efficiency)
  - [Unit (1/6): Introduction](#unit-16-introduction)
  - [Unit (2/6): Negotiate realistic performance targets](#unit-26-negotiate-realistic-performance-targets)
  - [Unit (3/6): Design to meet capacity requirements](#unit-36-design-to-meet-capacity-requirements)
  - [Unit (4/6): Achieve and sustain performance](#unit-46-achieve-and-sustain-performance)
  - [Unit (5/6): Improve efficiency through optimization](#unit-56-improve-efficiency-through-optimization)
  - [Unit (6/6): Summary](#unit-66-summary)

---


## Module (1/6): Introduction to the Microsoft Azure Well-Architected Framework

> **Context**: Module (1/6): Introduction to the Microsoft Azure Well-Architected Framework

### Unit (1/3): Introduction

[Read in English](#)

# Introduction

Imagine that you're building a new system on the cloud or migrating an existing system to the cloud. How do you instill confidence in your customers that their data is secure? Can your architecture handle a spike in traffic if a media report goes viral? Can your architecture handle the failure of one or more critical components? Are you using resources in the most efficient way?

The Azure Well-Architected Framework helps you to design, build, and continuously improve a secure, reliable, and efficient application. In this module, we introduce you to the framework, along with the pillars and principles that are essential to a great Azure architecture.

The concepts discussed in this module aren't all-inclusive. They represent some of the important considerations when you're building a solution on the cloud. For more details on the Azure Well-Architected Framework, visit the [Azure Architecture Center](/en-us/azure/architecture/framework?azure-portal=true) as you start planning and designing your architecture.

## Learning objectives

By the end of this module, you're able to:

* Describe the pillars of the Azure Well-Architected Framework.
* Identify key principles for creating a solid architectural foundation.

## Prerequisites

* Experience building or operating solutions by using core infrastructure technology such as data storage, compute, and networking.
* Experience building or operating technology systems to solve business problems.

---

> **Context**: Module (1/6): Introduction to the Microsoft Azure Well-Architected Framework

### Unit (2/3): Azure Well-Architected Framework pillars

[Read in English](#)

# Azure Well-Architected Framework pillars

The cloud has changed the way organizations solve their business challenges, and how applications and systems are designed. The role of a solution architect isn't limited to delivering business value through the functional requirements of the application. They must also ensure that the solution is designed in ways that are scalable, resilient, efficient, and secure.

Solution architecture is concerned with the planning, design, implementation, and ongoing improvement of a technology system. The architecture of a system must balance and align the business requirements with the technical capabilities that are needed to execute those requirements. The finished architecture is a balance of risk, cost, and capability throughout the system and its components.

## Azure Well-Architected Framework

The Azure Well-Architected Framework is a set of guiding tenets to build high-quality solutions on Azure. There's no one-size-fits-all approach to designing an architecture, but there are some universal concepts that apply regardless of the architecture, technology, or cloud provider.

These concepts aren't all-inclusive, but focusing on them can help you build a reliable, secure, and flexible foundation for your application.

The Azure Well-Architected Framework consists of five pillars.

![An illustration that shows the pillars of the Azure Well-Architected Framework.](https://learn.microsoft.com/en-us/training/modules/azure-well-architected-introduction/media/pillars.png)

### Reliability

Every architect's worst nightmare is having an architecture fail with no way to recover it. A well-architected cloud environment is designed to anticipate failure at all levels. This process involves creating a system that's resilient to failure and can self-heal. If an outage occurs, it should recover within the time that your stakeholders and customers expect.

The principles of the Reliability pillar can help achieve business goals. A reliable workload must continue to function even when things go wrong. It should be resilient enough to detect, manage, and quickly recover from failures. Additionally, it needs to be available so that users can access it when they need to, and at the quality that they expect.

![An illustration that shows two virtual machines in a virtual network. One of the machines is shown as failed, while the other is working to service customer requests.](https://learn.microsoft.com/en-us/training/modules/azure-well-architected-introduction/media/system-failure.png)

### Security

The Security pillar helps make your workloads resilient to security concerns. Security incidents can hurt your reputation, operations, and finances, so it's crucial that you add strong security measures. A secure workload is resilient to attacks. To see if your security measures are effective, ask yourself if your defenses are strong enough to stop attacks and limit damage. A key part of implementing security is building with a Zero Trust approach and following the CIA Triad: confidentiality, integrity, and availability.

![An illustration that shows the types of security threats and attacks that might affect your data in the cloud.](https://learn.microsoft.com/en-us/training/modules/azure-well-architected-introduction/media/security.png)

### Cost Optimization

When you set up your cloud environment, you might come across cost increases that you don't expect. Cost optimization is about making sure the money that your organization spends is put to good use. Architecture design is driven by business goals and must factor in return on investment (ROI) and financial constraints. The Cost Optimization pillar can help you figure out how to allocate your budget, define spending patterns and priority areas, and get the most out of your resources.

![An illustration that shows increasing quality, speed, and efficiency while maintaining decreasing costs.](https://learn.microsoft.com/en-us/training/modules/azure-well-architected-introduction/media/efficiency.png)

### Operational Excellence

Unreliable workloads can increase downtime, increase costs, and decrease customer satisfaction. The Operational Excellence pillar helps keep everything on track to ensure high-quality performance. A workload that operates smoothly has DevOps practices and procedures implemented, such as development, observability, and release management procedures. Standardized workflows and team cohesion can help minimize process variance, human error, and customer disruption.

### Performance Efficiency

It's important to make sure that your workload can handle changes in demand. When there's an increase in load, your workload needs to manage it without affecting user experience. And when the load decreases, it's important to conserve resources. It's vital that you monitor and manage the amount of capacity that your system has so that your applications run smoothly and efficiently. You need a solid strategy to keep performance targets on track over time.

![An illustration that shows how resources in the cloud scale dynamically based on demand, resulting in highly efficient usage. When resources are implemented at a fixed level, it results in inefficient usage during low demand and shortage during high demand.](https://learn.microsoft.com/en-us/training/modules/azure-well-architected-introduction/media/performance-demand.png)

## Trade-offs between pillars

In an ideal architecture, you'd build the most secure, high-performance, highly available, and efficient environment possible. However, as with everything, there are tradeoffs.

To build an environment with the highest level of all these pillars, there's a cost. That cost might be in money, time to deliver, or operational agility. Every organization has different priorities that affect the design choices that are made in each pillar. As you design your architecture, you need to determine which trade-offs are acceptable and which aren't.

When you're building an Azure architecture, there are many considerations to keep in mind. You want your architecture to be secure, scalable, available, and recoverable. To make that possible, you have to make decisions based on cost, organizational priorities, and risk.

1.

What's the primary focus of the Cost Optimization pillar?

To ensure workload quality through standardized workflows

To evaluate ROI and financial constraints

To enhance workload resiliency and recoverability

To improve security by using the CIA Triad and Zero Trust principles

To optimize your workload's ability to adjust to changes in demand

2.

What's the primary focus of the Operational Excellence pillar?

To ensure workload quality through standardized workflows

To evaluate ROI and financial constraints

To enhance workload resiliency and recoverability

To improve security by using the CIA Triad and Zero Trust principles

To optimize your workload's ability to adjust to changes in demand

3.

What's the primary focus of the Performance Efficiency pillar?

To ensure workload quality through standardized workflows

To evaluate ROI and financial constraints

To enhance workload resiliency and recoverability

To improve security by using the CIA Triad and Zero Trust principles

To optimize your workload's ability to adjust to changes in demand

4.

What's the primary focus of the Reliability pillar?

To ensure workload quality through standardized workflows

To evaluate ROI and financial constraints

To enhance workload resiliency and recoverability

To improve security by using the CIA Triad and Zero Trust principles

To optimize your workload's ability to adjust to changes in demand

5.

What's the primary focus of the Security pillar?

To ensure workload quality through standardized workflows

To evaluate ROI and financial constraints

To enhance workload resiliency and recoverability

To improve security by using the CIA Triad and Zero Trust principles

To optimize your workload's ability to adjust to changes in demand

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (1/6): Introduction to the Microsoft Azure Well-Architected Framework

### Unit (3/3): Summary

[Read in English](#)

# Summary

Architecture is the foundation of your application's design. Using the Azure Well-Architected Framework will give you the confidence that your app can sustainably meet the needs of your customers both now and in the future.

The architectural priorities and needs of every app are different. The five pillars in the Well-Architected Framework are an excellent guidepost that you can use to make sure that you've given enough attention to every aspect of your application:

* [Reliability](/en-us/training/modules/azure-well-architected-reliability)
* [Security](/en-us/training/modules/azure-well-architected-security)
* [Cost Optimization](/en-us/training/modules/azure-well-architected-cost-optimization)
* [Operational Excellence](/en-us/training/modules/azure-well-architected-operational-excellence)
* [Performance Efficiency](/en-us/training/modules/azure-well-architected-performance-efficiency)

Focusing on these pillars when designing your architecture ensures that you're laying a solid foundation for your applications in the cloud. With a solid foundation, you're able to drive innovation through your environment and build solutions that win your users' trust.

## Learn more

For more information on architecting solutions on Azure, visit the [Well-Architected Framework](/en-us/azure/architecture/framework) guide in the Azure Architecture Center.

---


## Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

> **Context**: Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

### Unit (1/7): Introduction

[Read in English](#)

# Introduction

The Reliability pillar in the Azure Well-Architected Framework helps ensure that your workload is resilient, available, and recoverable.

You have to be prepared for outages and malfunctions in your workload. A reliable workload must survive those events and **keep running smoothly**. It must be **resilient** enough to detect, withstand, and recover from failures quickly. It must also be **available** so that users can access it when they need to, at the promised quality level.

Your workload's architecture should include **reliability measures in its application code, infrastructure, and operations**. Design choices should strive to align with business requirements without making major trade-offs.

The concepts described in this module aren't all-inclusive of reliability in a workload, but they represent the core principles and some of their key approaches. For a complete overview of the Well-Architected Framework pillars, check out the [Azure Well-Architected Framework](/en-us/azure/well-architected) as you start planning and designing your architecture.

Each unit in this module dives into one [design principle](/en-us/azure/well-architected/reliability/principles) and three approaches for that principle. You can find examples of the approaches in each unit to see how they can be applied to real-world scenarios. The examples are all based on fictional companies.

---

> **Context**: Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

### Unit (2/7): Design for business requirements

[Read in English](#)

# Design for business requirements

| Gather business requirements based on what the workload needs to do. |
| --- |

Start by figuring out what your workload needs to do. Work together with business stakeholders and architects to set realistic and achievable business requirements based on your budget. These requirements should cover user experience, data, workflows, and any unique characteristics of your workload. To fulfill those requirements and the reliability targets that must be met, the team must have a common understanding of what's expected.

**Example scenario**

Contoso Insurance is in the early design phase of developing a web application to process claims for their policyholders. They've figured out their core user and system flows. The workload team has identified several Azure services that they'll use: Azure App Service, Azure SQL Database, Azure AI services, Azure Event Grid, and Azure Logic Apps.

## Identify reliability targets

**Set clear targets for how reliable each part of your system needs to be, including individual components, system and user flows, and the system as a whole.**

Metrics define what to aim for. Metrics help you understand complexities and whether the costs are within your budget. Use these targets to test your workload and ensure that it meets your standards. If it doesn't, see how long it takes to return to the ideal state.

Compliance requirements should have clear outcomes for important flows. Focus on these flows to highlight the most sensitive areas.

*Contoso's challenge*

* The workload team wants to optimize resource spending to make the workload reliable.
* They've divided the workload into flows and rated them based on importance.

*Applying the approach and outcomes*

* The team determines that the claim submission and approval flow has the highest reliability requirements because doctors and patients rely on it.
* The workload team identifies the components that support this flow and set reliability measures to meet the targets.

## Understand platform commitments

**Understand the reliability metrics that your cloud platform guarantees, and consider the limits, quotas, and capacity constraints for services.**

Service-level agreements (SLAs) vary by service. Not all services and features are covered equally. Having a good understanding of coverage and limits can help you detect drift and build resiliency and recovery mechanisms.

*Contoso's challenge*

* The workload team and stakeholders need the app's data to have a recovery time objective (RTO) of no more than 30 seconds for critical flows.

*Applying the approach and outcomes*

* After the team reviews Microsoft SLAs, they decide to deploy the business critical tier with active geo-replication to achieve this RTO target.

## Determine dependencies and their effect on resiliency

**When you divide your workload into components, document all internal and external dependencies, and identify how problems with these dependencies might disrupt your flows.**

Keeping track of dependent infrastructure, services, APIs, and functions that other teams or partners develop helps you determine whether the workload can run without them. It also helps you understand cascading failures and improve downstream operations. Developers can design resilient systems to handle potential failures when you use external services.

*Contoso's challenge*

* The claim submission and approval flow relies on a small reference dataset that's hosted and managed by a different department within Contoso Insurance.
* The dataset is updated multiple times a day during normal working hours.
* The app is being designed to handle some outdated reference data, but the data must always be available to the app.

*Applying the approach and outcomes*

* The workload team talks to the team that supports the reference dataset. They learn that the reliability target for the dataset is lower than the flow that will use it.
* The team adds design tasks to the backlog to create a local cache of the dataset and a background job to update the cache nightly. This solution ensures the data doesn't become too outdated.

## Check your knowledge

1.

Which aspect of the workload do you NOT need to define reliability targets for?

The workload's system and user flows.

The security monitoring system that monitors the workload.

The workload's individual components.

The workload as a whole.

2.

When you divide your workload into components, which aspects should you consider for your reliability design?

Internal dependencies only.

External dependencies only.

All internal and external dependencies.

Only dependencies that are involved in critical flows.

3.

The Contoso Insurance workload team is interested in learning about the guaranteed uptime for different Azure App Service SKUs. Where should they research this information?

The Microsoft SLAs for online services documentation.

The Azure App Service pricing page.

The Azure App Service documentation.

The Azure App Service FAQ.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

### Unit (3/7): Design for resilience

[Read in English](#)

# Design for resilience

| Ensure that the workload continues to run with full or reduced functionality. |
| --- |

You should be ready for component malfunctions, platform outages, performance degradations, and other problems. Build your system to be resilient and handle these faults gracefully.

**Example scenario**

Contoso Air is a commercial airline that has an in-house development department. The main line of business (LOB) application is a booking solution that lets customers book flights directly with Contoso Air. The app is built in Azure and uses Azure App Service, Azure Cosmos DB, Azure Functions, Azure Logic Apps, and Azure Service Bus.

## Determine failure risks

**Identify where the system might fail, especially in critical areas, and determine the effect on user and system flows.**

Analyze the failure case, blast radius, and intensity of fault for each potential failure point. Failures can range from relatively minor problems like the temporary loss of a back-end process to major outages from disasters. Performing this analysis helps you design ways to handle faults at the component level.

*Contoso's challenge*

* The LOB app provides many key functions, from marketing to commerce. The workload teams identified the ticket purchase user flow as the most critical flow. They want to add more reliability measures to ensure that this flow is resilient.
* They set aside time for improvements like separating components and redesigning flows, but they want to focus on the highest value improvements.

*Applying the approach and outcomes*

* The team identifies the external payment gateway as a potential failure point. The gateway is highly available, but users might experience occasional transient faults from network problems or high request volumes. If multiple requests happen at the same time, the gateway might reject some requests because it's overloaded.
* The team determines that users have to resubmit requests if the gateway rejects them, causing a negative user experience.

## Implement self-preservation mechanisms

**Use design patterns and separate the design into modules to isolate faults so that your system can protect itself.**

By building self-preservation capabilities into the system, you can prevent a problem from affecting downstream components. Your system will be able to mitigate transient and permanent failures, performance bottlenecks, and other problems that might affect reliability. You can also minimize the impact of any problems.

*Contoso's challenge*

* The team wants to reduce the chances of temporary errors causing users' payment requests to be rejected. The errors are often short-lived, so there's a good chance that the same request will go through if the user tries again.

*Applying the approach and outcomes*

* The team adds custom logic in the flow to retry the transaction after a short delay when a retryable failure is detected.
* They're changing the design to use the Retry pattern. This pattern makes the wait time between retries slightly longer until the request goes through or reaches the maximum number of attempts.
* The team also decides to separate the user interaction and back-end payment processing by using an event-driven approach with Service Bus. After the maximum number of retries, if the system still can't process the message, the back-end processor stops processing that request and leaves it in the queue for later processing.

## Build comprehensive redundancy and resiliency

**Build redundancy in layers and resiliency on various application tiers.**

Create backups for physical utilities and data. Aim for redundancy in the functional layer that covers services, operations, and personnel. Redundancy helps minimize single points of failure. For example, if an outage affects one or more components, an availability zone, or an entire regional, a redundant deployment such as an active-active or active-passive deployment helps you meet uptime targets.

Adding intermediaries prevents direct dependency between components and improves buffering. These benefits improve the resiliency of the system.

*Contoso's challenge*

* Adding retries and separating the payment gateway calls from the UI by using Service Bus dramatically increased the reliability of this flow. But the business stakeholders still worry about data loss if there's a major failure in the primary region.

*Applying the approach and outcomes*

* The team decides to upgrade to the Service Bus premium tier. This upgrade lets them use availability zones, which means that multiple copies of the data are stored across three physically separated facilities. So if one datacenter goes down completely, the service can handle it without any problems.
* The team configures Service Bus geo-disaster recovery to continuously replicate data to a secondary region. So if the primary region fails completely, the secondary region can take over.

## Check your knowledge

1.

What capabilities should you design into your workload to ensure that it's resilient to malfunctions?

Monitoring and alerting

Health modeling

Threat analysis

Self-preservation

2.

What is an example of adding redundancy in your workload?

Increasing the retention policy for your workload's data

Purchasing reserved instances for your workload's compute resources

Enabling Transparent Data Encryption (TDE) for your workload's data

Enabling geo-replication for your workload's data

3.

The workload team needs to understand how a DDoS attack might affect the workload. What should the team do before any testing?

Research the Microsoft SLAs for the Azure services used by the workload.

Enable autoscaling for the workload's compute resources.

Ensure that the Azure Cosmos DB account used by the workload has geo-replication enabled.

Perform a failure mode analysis.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

### Unit (4/7): Design for recovery

[Read in English](#)

# Design for recovery

| Create a workload that can anticipate and recover from most failures with minimal disruption to the user experience and business goals. |
| --- |

Even highly resilient systems need disaster preparedness approaches, in both architecture design and workload operations. On the data layer, you should have strategies that can fix any corruption.

**Example scenario**

Contoso hosts a large amount of data on an on-premises SQL Server database and recently modernized their analytics solution for the data with Azure services.

The new analytics solution uses Azure Analysis Services, Azure Data Factory, Azure Synapse Analytics, Power BI, and Azure Virtual Machines. All users are internal. After thinking about availability needs, the team decides to keep everything in one region.

The data is ingested by using Azure Data Factory, processed, and then saved to the Analysis Services storage. Part of the process requires a legacy windows process, deployed to a virtual machine (VM) in the cloud.

## Be prepared for disasters

**Have structured, tested, and documented recovery plans that match your recovery targets. Plans must cover all components in addition to the system as a whole.**

A well-defined process leads to a quick recovery that can prevent negative impacts on the finances and reputation of your business. Regular recovery drills test the process of recovering system components, data, and failover and failback steps to avoid confusion when time and data integrity are crucial.

*Contoso's challenge*

* The solution is only used internally and isn't considered mission-critical. So, the workload team and business stakeholders agree that rebuilding the solution in a secondary region is a sufficient recovery model if the Azure region where it's deployed goes down or the entire solution becomes unavailable for some other reason.
* The workload team outlines how to build the solution in another region in their disaster recovery (DR) plan. But they haven't done a full DR drill yet.

*Applying the approach and outcomes*

* After a regional outage, the DR response team follows the DR plan's instructions to redeploy the analytics solution in another region.
* The team finds gaps in the DR plans for some of the operations required to deploy the solution. The plan is updated to make the recovery more efficient in the future.
* The workload team and stakeholders agree to speed up the planned DR testing to ensure that the updated plan works better.

## Address stateful data

**Ensure that you can fix data for all stateful components within your recovery targets.**

Backups are essential to getting the system back to a working state by using a trusted recovery point, like the last-known good state.

Immutable and transactionally consistent backups ensure that data can't be changed and that the restored data isn't corrupted.

*Contoso's challenge*

* The workload team decides to move the SQL databases to Azure to speed up the analytics processing times. The VMs use one of the databases a lot during the analytics process. So the team needs to ensure that the database state can be recovered with the lowest possible recovery point objective (RPO).

*Applying the approach and outcomes*

* The databases are over 4 TB each, so the team can't move them to Azure SQL Database right now. Instead, the team moves them to Azure VMs that run SQL Server 2022.
* The team decides to use the Automated Backup function for all databases, including critical databases that the VMs use.
* For the critical databases, they're also using the Managed Instance link function to actively replicate the databases to an Azure SQL Managed Instance.

## Add automated self-healing capabilities to the design

**Use design patterns to add resilience to your workload through self-healing mechanisms.**

Self-healing capabilities enable parts of the workload fix themselves by recovering affected components and, if needed, switching to backup infrastructure.

Self-healing automation helps reduce risks from external factors like human intervention and fixes problems faster.

*Contoso's challenge*

* The Windows process that Azure Data Factory used for data ingestion was initially deployed to multiple VMs for increased availability.
* The legacy Windows process has crashed a few times, which requires a VM restart. The overall processing time hasn't been affected much because of the level of redundancy. But the team wants to use a solution that automates the detection of the failure and recovery.

*Applying the approach and outcomes*

* The team decides to implement an Azure Virtual Machine Scale Set solution. This solution is configured to deploy the Application Health Extension to continuously monitor the health of the VM process.
* With Automatic Instance Repair enabled, the scale set can repair the component by restarting the VM or creating a new instance based on the same image.

## Check your knowledge

1.

Which of the following is an example of metrics that help drive your disaster recovery plans?

Number of successful backups per day

Average time between deployment failures

Hours of downtime per month

Average time to restore a database from backup

2.

Which of the following scenarios is an example of how to deal with stateful data for recovery purposes?

Moving cold data to archive storage

Migrating from App Service to Azure Kubernetes Service (AKS)

Using Azure SQL Database instead of SQL Server on a VM

Changing from a single region deployment of Azure Cosmos DB to a multi-region deployment

3.

Contoso has a mission-critical line-of-business application in Azure. What is one way they could implement self-healing to improve the reliability of their application?

Use Azure Monitor actions to automatically restart the application if it fails

Use Azure Policy to check for compliance with the company's security policies

Increase the backup frequency of the application's database

Use Azure Advisor to identify potential performance problems with the application

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

### Unit (5/7): Design for operations

[Read in English](#)

# Design for operations

| Anticipate failures early. |
| --- |

Test failures early and often during development. Determine how performance problems affect reliability. For the sake of root cause analysis and postmortems, ensure that all teams can see the status of dependencies and ongoing failures. Use insights, diagnostics, and alerts from observable systems to manage incidents and improve continuously.

Contoso University runs a web app built on microservices that provides education services, like online classes, for Contoso's faculty and students. The workload is built on Azure App Service, Azure SQL Database, Microsoft Entra ID, Azure Key Vault, Azure Service Bus, Azure Monitor, and Azure DevOps.

## Add robust monitoring

**Build observable systems that can correlate telemetry.**

Monitoring and diagnostics are crucial operations. If something fails, you need to know that it failed, when it failed, and why it failed. Observability at the component level is fundamental, but overall monitoring of components and flows provides a holistic view of the health status. This data helps site-reliability engineers prioritize their efforts to fix problems.

*Contoso's challenge*

* The workload application is deployed as part of a suite of five decoupled services across multiple functional tiers.
* The team wants to be able to analyze transactions and users requests as they move through various tiers of the solution to identify bottlenecks that can cause instability and troubleshoot efficiently.

*Applying the approach and outcomes*

* The workload team uses Application Insights to capture logs and metrics and configures logging for all platform services. All logs are forwarded to the workload's Azure Monitor workspace.
* Data in the Azure Monitor workspace can be used to analyze the health of individual components and the overall solution.
* Correlating entries that belong to the same request across components and tiers helps the team determine the workload health and troubleshoot problems more easily.

## Predict potential problems and unusual behavior

**Use prioritized and actionable alerts to make reliability problems visible. Invest in reliable processes and infrastructure to speed up triage.**

Site reliability engineers can be notified of problems immediately. They can handle ongoing live site incidents and proactively address potential failures that predictive alerts identify before they become live incidents.

*Contoso's challenge*

* The team expects a traffic surge at the start of each term as students register for classes, access syllabi, and buy textbooks.
* During this critical period of the academic year, the team needs to ensure that there's enough capacity to handle the increased load. They must be able to react quickly to other potential availability problems that might come up.

*Applying the approach and outcomes*

* The team configures the web and database tiers to automatically scale out so there's extra capacity before the expected increase in demand and capacity is added as load increases.
* The emergency response plan is updated so that the incident response team prioritizes alerts related to the stressed flows during this period.

## Test for reliability risks

**Simulate failures and run tests in production and preproduction environments.**

It's helpful to experience failures in production so you can set realistic expectations for recovery. This practice allows you to make design choices that gracefully respond to failures. And you can test thresholds that you set for business metrics.

*Contoso's challenge*

* Communication between the web tier and the student registration REST service in this workload relies on client certificates.
* After the term begins, the student registration functionality isn't used much. So if that certificate expires, the problem might go undetected for some time.
* During the last registration period, there were several interruptions to the service because the system didn't handle transient connectivity failures well. The team made some code improvements to handle transient failures but doesn't know how the functionality will behave in real production scenarios.

*Applying the approach and outcomes*

* The team creates synthetic transaction testing to run in production monthly. This testing simulates several flows, including the registration flow.
* Alerting is set up for the synthetic transaction tests, so the team gets notified if there's a failure, like expiring certificates.
* The team adds chaos testing to their software development life cycle (SDLC). They do routine chaos testing and capture the results to validate self-preservation techniques and help uncover unknown reliability problems.

## Check your knowledge

1.

True or false: An example of making a workload observable is instrumenting the application to emit telemetry data.

True.

False.

2.

What is an attribute of a well-designed alerting strategy?

Alerts are sent to a single person.

Most alerts are informational only and don't require action.

Alerts are actionable.

Only critical alerts have email notifications enabled.

3.

What is one way Contoso can prove that their workload can operate in a degraded state?

By running a tabletop disaster recovery exercise.

By simulating a component failure in production.

By running a load test.

By running a security audit.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

### Unit (6/7): Keep it simple

[Read in English](#)

# Keep it simple

| Don't make the architecture design, application code, and operations too complex. |
| --- |

It's often what you take away rather than what you add that makes solutions more reliable. Keeping things simple helps avoid control problems, cuts down on inefficiencies, and prevents misconfigurations or unexpected problems. But oversimplification can introduce single points of failure. It's all about finding a balance.

**Example scenario**

Contoso Travel is buying and integrating a small startup company that has a popular web-based travel app. The app is popular because it gets great deals with hotels and airlines and uses social media for targeted marketing.

The startup's app was built by using Node.js and runs on virtual machines (VMs) hosted both in their datacenter and on Amazon Web Services (AWS).

## Keep workload components simple

**Only add components to your setup if they help you reach your business goals. Focus on the essentials.**

Designing for business requirements can lead to a straightforward solution that's easy to run and manage. Avoid having too many critical parts, because each one can be a potential failure point.

*Contoso's challenge*

* A component of the new app lets users give feedback on the website after they make a reservation. Most users skip this feature. Instead, they prefer using the company's social media for feedback, which is used more often for marketing and user interaction.

*Applying the approach and outcomes*

* As part of the initial release of the Contoso Travel-branded version of the app, the team removes the website feedback feature.
* A smaller codebase means lower maintenance and operation costs. And it doesn't affect the business requirements.

## Standardize your software development life cycle

**Set clear standards for coding, deployment, and processes, and document them. Use automated checks to enforce these standards.**

Standards help keep things consistent and reduce human errors. Using standard naming conventions and code style guides can maintain quality and make it easy to identify assets for troubleshooting.

*Contoso's challenge*

* The startup's development team lacks defined standards. They use overlapping libraries, don't enforce coding styles, and their release pipelines lack formal, automated testing gates.
* The Contoso team finds the new codebase hard to maintain because of inconsistent styles and library usage.
* There are a lot of problems after major updates in production. Sometimes the team needs to roll back the updates or apply hot-fixes during deployment. Because of these frequent problems, the entire team needs to help whenever they release updates to production. To make matters worse, these problems are hurting Contoso's reputation and giving users a bad experience.

*Applying the approach and outcomes*

* The team that supports the new app works to enforce coding styles, standardize libraries and design patterns, and formalize release gates on automated tests.
* They document all new tools, design patterns, and styles so that it's easier to maintain the workload and spot deviations during code reviews.

## Minimize your operations and development burden

**Use platform-provided features and prebuilt assets to meet business targets effectively.**

This approach saves development time and relies on proven practices used in similar projects.

*Contoso's challenge*

* For the initial release of the Contoso Travel-branded app, the team moves the Node.js solution from VMs to Azure App Service to benefit from its built-in reliability features.
* The VM version has a lot of custom code for instrumentation.

*Applying the approach and outcomes*

* During the initial migration to App Service, the team removes all custom instrumentation code by using Application Insights autoinstrumentation.
* They also take advantage of other App Service functions like autoscaling, Azure Key Vault integration, and zonal redundancy.

## Check your knowledge

1.

Why should you try to minimize the number of components in your workload?

Minimizing the components in your workload reduces the complexity, which makes it easier to manage and troubleshoot.

Minimizing the number of components in your workload means that you don't have to monitor the workload.

Minimizing the number of components in your workload means that you can use services that are in preview.

Minimizing the number of components in your workload reduces the need to enable scaling.

2.

What elements of your software development lifecycle should be standardized?

Development languages, frameworks, and tools

Documentation

Testing

All of the above

3.

How did moving to Azure App Service help the Contoso team simplify their workload?

It saved them from having to rewrite the application.

It allowed them to reduce the amount of code they had to maintain.

It allowed them to containerize their application.

It allowed the team to move to a serverless architecture.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/6): Microsoft Azure Well-Architected Framework - Reliability

### Unit (7/7): Summary

[Read in English](#)

# Summary

In this module, you learned about the five key principles of the Reliability pillar in the Azure Well-Architected Framework.

Outages and malfunctions are normal for cloud workloads on distributed systems. So it's important to design your system to handle these problems and build in reliability measures to keep things running smoothly. Focus on maximizing availability with redundancy, scalability, design patterns, and good operational practices. When problems do happen, aim to minimize their impact by using proven design patterns. A strong observability platform helps teams react efficiently to potential or active problems.

Balancing reliability with other pillars like Performance Efficiency and Cost Optimization is crucial for success.

## Learn more

To learn more about the Well-Architected Framework and Azure services that improve reliability, see the following resources:

* [Reliability design principles](/en-us/azure/well-architected/reliability/principles)
* [Design review checklist for Reliability](/en-us/azure/well-architected/reliability/checklist)
* [Reliability trade-offs](/en-us/azure/well-architected/reliability/tradeoffs)
* [Cloud design patterns that support reliability](/en-us/azure/well-architected/reliability/design-patterns)

---


## Module (3/6): Microsoft Azure Well-Architected Framework - Security

> **Context**: Module (3/6): Microsoft Azure Well-Architected Framework - Security

### Unit (1/7): Introduction

[Read in English](#)

# Introduction

The Security pillar in the Azure Well-Architected Framework helps ensure that your workload is as secure as you need it to be.

A Well-Architected workload must be built with a Zero Trust approach. A secure workload can withstand attacks and follows the security principles of confidentiality, integrity, and availability, also known as the *CIA Triad*, while meeting business goals. Even small problems can cause major damage to the brand and reputation of the workload or organization.

To measure how secure your overall strategy is, start with these questions:

* Do your defenses make it hard and costly for attackers to compromise your system?
* Are your security measures effective in limiting the impact of an incident?
* Do you understand how valuable your system is to an attacker and the impact if it's compromised?
* Can the workload and operations quickly detect, respond to, and recover from disruptions?

Incorporating the [Microsoft Zero Trust model](/en-us/security/zero-trust/zero-trust-overview) helps guide your system design and reduce security risks.

The concepts described in this module aren't all-inclusive of security in a workload, but they represent the core principles and some of their key approaches. For a complete overview of the Well-Architected Framework pillars, check out the [Azure Well-Architected Framework](/en-us/azure/well-architected) as you start planning and designing your architecture.

Each unit in this module dives into one [design principle](/en-us/azure/well-architected/security/principles) and three approaches for that principle. You can find examples of the approaches in each unit to see how they can be applied to real-world scenarios. The examples are all based on fictional companies.

---

> **Context**: Module (3/6): Microsoft Azure Well-Architected Framework - Security

### Unit (2/7): Plan your security readiness

[Read in English](#)

# Plan your security readiness

| Make security a part of your design and operations with minimal hassle. |
| --- |

As a workload owner, you share the responsibility to protect assets with your organization. You should create a security readiness plan that aligns with business priorities and leads to clear processes, proper investments, and defined responsibilities. The plan should include workload requirements and factor into your strategy for reliability, health modeling, and self-preservation.

You need to protect the organizational assets and the workload itself from attacks by using Zero Trust principles and the CIA Triad.

Don't let functional and nonfunctional requirements, budget constraints, and other considerations restrict security investments. Engineer and plan security investments with those constraints and restrictions in mind.

**Example scenario**

Contoso Supermarket wants to create a customer loyalty program by using Near Field Communication (NFC) on customer phones for self-checkout and cashier-assisted checkout. Customers can self-enroll at kiosks in the store. The back-end processing solution will be cloud-hosted, but the design isn't finalized yet.

## Optimize security through segmentation

**Use segmentation to plan security boundaries in the workload environment, processes, and team structure to isolate access and function.**

**Base your segmentation strategy on business needs, like the importance of components, division of labor, privacy concerns, and other factors.**

To reduce operational friction, define roles and responsibility clearly. This exercise helps you identify the level of access for each role, especially for important accounts.

Isolation limits exposure of sensitive flows to only roles and assets that need access. Too much exposure can lead to information leaks.

*Contoso's challenge*

* In the spirit of simplicity, the team has historically favored low overhead approaches. These approaches have included grouping components and organizing individuals into security groups to simplify access management.
* A QA intern had broad access because of their security group membership. Unfortunately, their account was compromised in a social engineering attack.
* This attack compromised the confidentiality of that deployment and all other deployments on the same application platform.

*Applying the approach and outcomes*

* Luckily, the compromised environment was just an early test prototype for the new customer loyalty program, so no production systems were affected.
* The security team plans to invest time and money to isolate components that handle personal data, like addresses and emails, from components that don't, like coupons. They'll design access controls that are need-to-know and just-in-time (JIT) where possible, and isolate networks within the workload and back into Contoso to protect the organization.
* Segmentation helps contain the impact of a compromise.

## Respond to incidents efficiently

**Make sure there's an incident response plan for your workload. Use industry frameworks that define the standard operating procedure for preparedness, detection, containment, mitigation, and post-incident activity.**

During a crisis, avoid confusion by having a clear security incident response plan. Responsible roles can focus on execution without wasting time on uncertain actions. A comprehensive plan helps you meet remediation requirements.

*Contoso's challenge*

* The workload team is setting up retailer support channels, customer support channels, and technical on-call rotations for support escalations and outages.
* They haven't addressed security specifically and don't know what Contoso offers for support.

*Applying the approach and outcomes*

* The workload team works with the Contoso security team to understand compliance requirements for handling personal data from both an organization perspective and external compliance perspective.
* The team builds a security detection, mitigation, and escalation plan, including communication for incidents.
* The team now feels just as comfortable with security incident preparedness as they do with their reliability support. They plan to practice handling incidents before they go live.

## Codify secure operations and development practices

**Set clear team-level security standards for your workload's life cycle and operations, including how to write code, approve changes, release updates, and handle data.**

Having robust security habits helps avoid mistakes and keeps things running smoothly. When everyone follows the same approach, it's easier to stay on track and work efficiently.

Over time, sticking to these standards helps you spot ways to improve and maybe even automate steps to save time and boost consistency.

*Contoso's challenge*

* After getting ready to handle incidents, the team realized they need to invest in preventing problems before they happen.
* They don't have a specific secure development process yet. They plan to reuse processes that they used on past projects.

*Applying the approach and outcomes*

* This workload doesn't store highly sensitive data like credit card information, but the team still treats their customers' data with care. They're aware of local and federal regulations that must be followed for the types of data that they store.
* The team invests in learning about current industry-standard secure development and operations practices and starts using measures that they hadn't used before.
* The team also shares their learnings with the Contoso security team so that everyone across the company can benefit from the improvements.

## Check your knowledge

1.

How does segmentation benefit your approach to security?

Segmentation allows you to isolate access to resources based on the principle of least privilege.

Segmentation blocks all access to resources, which prevents attackers from accessing them.

Segmentation forces all users to use multifactor authentication (MFA) to access resources.

Segmentation forces all users to use single sign-on (SSO) to access resources.

2.

What type of plan helps you quickly detect and respond to security incidents?

A disaster recovery plan

A business continuity plan

A security incident response plan

A DDoS mitigation plan

3.

True or false: Contoso's secure development practices help the team ensure that all code is developed in a consistent standard manner.

True

False

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/6): Microsoft Azure Well-Architected Framework - Security

### Unit (3/7): Design to protect confidentiality

[Read in English](#)

# Design to protect confidentiality

| Keep privacy, regulatory, application, and proprietary information safe by limiting who can access it and hiding details when needed. |
| --- |

You can classify workload data by user, usage, configuration, compliance, intellectual property, and other criteria. But no matter how it's classified, it should only be shared within trusted boundaries. To protect confidentiality, focus on access controls, opacity, and keeping an audit trail of activities related to the data and system.

**Example scenario**

Contoso Rise Up provides a multitenant, software as a service (SaaS) offering that helps nonprofits manage fundraising and donations. They've been in the market for a few years and have a solid client base. The solution is built on Azure Red Hat OpenShift and Azure Database for PostgreSQL. It offers both isolated and shared tenant options to meet different budget needs.

## Strictly limit access

**Only give access to people who really need it, and only for as long as they need it.**

Even trusted users shouldn't have open-ended access. Keep permissions tight and time-limited, so the system stays protected from misuse or mistakes.

*Contoso's challenge*

* Contoso Rise Up is known for great customer support. To help troubleshoot quickly, the support team has full access to customer data.
* The support team is regularly trained on ethical access.
* Unfortunately, one upset employee broke that trust. They copied and publicly shared a donor list. The person was fired, but the damage to Contoso Rise Up's reputation was already done.

*Applying the approach and outcomes*

* Contoso Rise Up strictly grouped users in Microsoft Entra ID and set up role-based access (RBAC) to control who can access what.
* All data access now requires approval, is time-limited, and gets logged.
* These rules apply across the workload and customer support teams, so there's no more standing access to customer data.

## Identify confidential data through classification

**Figure out what kind of data you have, how sensitive it is, and what could go wrong if it got out. Label the data accordingly so that you can apply the right level of protection where needed.**

This evaluation helps you rightsize security measures. You can also identify high-risk data and components that might affect your workload or be exposed. This exercise helps get everyone on the same page about how to handle different types of data.

*Contoso's challenge*

* The donor management system stores many different types of data:

  + Internal information like Contoso Rise Up's customer list
  + Customer-owned data like donor lists
  + Donor-specific data like mailing addresses
  + Nonsensitive data like stock images and document templates
* The workload team hasn't classified the data. They've applied security broadly across the dataset.

*Applying the approach and outcomes*

* The workload team follows Contoso's data classification guidelines and flags data stores, columns, storage accounts, and other storage resources with metadata to indicate the type and sensitivity of the data.
* This activity helps make sure that each level of sensitive data is properly handled throughout the entire system, including logging statements and backups.
* The team finds relatively sensitive data in a lower security database and nonsensitive data in a higher security database. They're reorganizing the data to match security levels with the data type.
* They also plan to use data masking on key fields to better protect data confidentiality, so even authorized users only see what they need.

## Apply encryption at every step of the data life cycle

**Use encryption to protect your data, whether it's in storage, moving across the network, or being processed. Base your encryption strategy on how sensitive the data is.**

By following this approach, even if someone manages to get access, they can't read anything without the right keys.

Sensitive data includes configuration information that's used to gain further access inside the system. Data encryption can help you contain risks.

*Contoso's challenge*

* Contoso Rise Up backs up each PostgreSQL database by using the built-in point-in-time restores. To be safe, they also make a daily backup that's consistent and store it separately in a storage account.
* The disaster recovery storage account is restricted with just-in-time access and only a few Microsoft Entra ID accounts can access it.
* During a recovery drill, an employee tried to access a backup and accidentally copied the backup to network share in the Contoso organization.
* A few months later, this backup was discovered and reported to Contoso's privacy team. They did a full investigation into how it was accessed and what happened to it up to the time when the incident was discovered. Luckily, no sensitive information was exposed, and the file was deleted after they finished their investigation and audit.

*Applying the approach and outcomes*

* The team now has a clear rule that all backups must be encrypted at rest by using Azure Storage Service Encryption. And the encryption keys must be secured in Azure Key Vault.
* Even if a backup ends up somewhere it shouldn't, the data inside it is useless without the decryption key. So a privacy breach is much less likely.
* The disaster recovery plan now includes standard guidance about how to properly handle backups, including how and when to safely decrypt a backup.

## Check your knowledge

1.

Which type of user needs access to confidential customer data?

A customer service representative who needs to resolve customer problems.

A marketing employee who sends out marketing emails to customers.

A sales executive who needs to create a report for management.

A finance employee who needs to create invoices for customers.

2.

True or false: Data classification is a process that you should perform only once.

True

False

3.

What is an example of how Contoso applied encryption to protect data integrity?

They used Azure Disk Encryption to encrypt data on their virtual machines.

All of the data was encrypted by default.

They used Azure Storage Service Encryption to encrypt data in their storage accounts.

They used Azure Key Vault to encrypt data in their storage accounts.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/6): Microsoft Azure Well-Architected Framework - Security

### Unit (4/7): Design to protect integrity

[Read in English](#)

# Design to protect integrity

| Make sure your system stays reliable and does what it's supposed to, without getting tampered with or disrupted. The system should keep your data safe and trustworthy from start to finish. |
| --- |

Add controls to protect everything from your code and workflows to your data, and even the underlying infrastructure like the OS and run process. If any part of the system is compromised, it can open the door to bigger problems like data leaks or outages.

**Example scenario**

Contoso Paint Systems creates vapor sensing and ventilation control systems for industrial spray painting machines. Their system also tracks air quality for environmental reporting. They have a cloud-based app that supports their IoT devices in the painting booths. On-premises components of the app run on Azure Stack HCI and custom IoT devices. Right now, they're in the prototype phase, but the workload team aims to launch the production version within a year.

## Defend your supply chain

**Make sure your tools, libraries, and build systems are safe from tampering. Scan for vulnerabilities during builds and while things are running.**

Knowing where your software comes from and checking that it's legitimate throughout the life cycle helps you catch problems early and fix them before they reach production.

*Contoso's challenge*

* The engineering team is setting up their build and release pipelines, but they haven't made sure the build system is secure or reliable yet.
* They're using some open-source tools in both their firmware and cloud systems.
* They've heard how supply chain attacks or insider threats can sneak in bad code that could mess with systems or leak data. If their customer's environmental reporting gets compromised, it could be a huge problem for both Contoso and the customers.

*Applying the approach and outcomes*

* The team updates their build processes for both firmware and back-end cloud systems to include security scans for common vulnerabilities and exposures (CVEs) and malware in dependencies, code, and packages.
* They also look at anti-malware options for their Azure Stack HCI setup, such as Windows Defender Application Control.
* These steps help make sure the software and firmware that they ship doesn't do anything unexpected, and that their customers' reporting stays accurate and secure.

## Employ strong cryptographic mechanisms

**Use strong cryptography, like encryption, certificates, and code signing, to build trust. Make sure only trusted sources can decrypt these mechanisms.**

When you adopt this approach, only trusted sources can access or change your system and data.

Even if someone intercepts encrypted data, they can't read it without the right key. And digital signatures help confirm that nothing was tampered with along the way.

*Contoso's challenge*

* The devices that they chose for sensing and data transfer don't have enough processing power to support HTTPS or custom encryption.
* The workload team plans to use network boundaries as their primary isolation technique.
* A risk review flagged that unencrypted communication between IoT devices and control systems could be a big problem. Just segmenting the network isn't enough.

*Applying the approach and outcomes*

* They worked with the device manufacturer to upgrade to a more powerful model. The new devices support certificate-based communication and can verify signed firmware before running it.

## Optimize the security of your backups

**Make sure your backups are encrypted and can't be changed after they're saved, especially when they're being moved or copied.**

When you adopt this approach, if you ever need to recover data, you can trust that the backup wasn't tampered with, either by accident or on purpose.

*Contoso's challenge*

* Contoso generates the Environment Protection Agency emissions report every month, but they only need to submit it three times a year.
* They store the report in an Azure Storage account as a backup, just in case something goes wrong with the main system.
* The backup report isn't encrypted and is sent over HTTPS to the storage account.

*Applying the approach and outcomes*

* After doing a security gap analysis, the team realizes that the unencrypted backup is a risk.
* They now encrypt the report and store it in Azure Blob Storage by using the write-once, read-many (WORM) setting, which keeps the file from being changed.
* They also add a check. The system now compares a Secure Hash Algorithm (SHA) hash of the report with the backup to make sure nothing is altered.

## Check your knowledge

1.

How does threat scanning benefit your supply chain?

Scanning can help detect vulnerabilities in your code.

Scanning prevents attackers from exploiting vulnerabilities in your software.

Scanning ensures that your code is free of vulnerabilities.

Scanning ensures that your code is free of malware.

2.

Which of these are examples of cryptographic controls?

Using the Azure SQL Database firewall function to block access to a database.

Using code signing and encryption.

Using Azure Policy to enforce security baselines.

Using Microsoft Sentinel to scan your environment.

3.

How did Contoso ensure that their report backup is immutable?

They automatically move the report to archive storage after it's created.

The backup is only kept on VM disk storage.

The report is automatically deleted after 30 days.

The report is backed up to Azure Storage by using the WORM feature.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/6): Microsoft Azure Well-Architected Framework - Security

### Unit (5/7): Design to protect availability

[Read in English](#)

# Design to protect availability

| Use strong security controls to help your system stay up and running, even if there's a security incident. Ensure that your data stays accurate during the incident and after the system recovers. |
| --- |

You should find the right balance between keeping things running smoothly and keeping them secure. The system should always be up so people can get to the data they need. But at the same time, only the right people should have access, and the data should be trustworthy. Security controls should block bad actors but not slow down legitimate users.

**Example scenario**

Contoso Concierge runs a hotel management software system used by over 50 hotel brands across the United States. It handles bookings, check-ins, guest services, and housekeeping. The system is cloud-based, runs in two United States regions, and is mostly hosted on virtual machine scale sets. Hotel staff access it through a browser.

## Enhance reliability through robust security

**Use security controls and design patterns to stop attacks and bugs from overloading the system or locking people out.**

This approach helps keep the system up and running, even if someone tries to take it down with something like a distributed denial of service (DDoS) attack.

*Contoso's challenge*

* The workload team and the workload's stakeholders know that this system must be extremely reliable because hotel guests rely on it for both business and leisure travel. If it goes down, hotels can't run properly.
* The team has put a lot of effort into testing functional and nonfunctional requirements to make sure the system works well and stays operational, including using safe ways to roll out updates.
* They've focused on keeping things reliable, but they haven't paid as much attention to security. A recent update had a bug that hackers took advantage of, crashing the system for several hotels. The attack overloaded servers in one region for over four hours, causing major problems for guests and staff.
* The attacker used the app's servers to sneak in requests to a regional storage system and pull up fake folio data. One of those fake folios was huge and caused the servers to run out of memory. Then, when users tried again, it spread the problem to all the servers.

*Applying the approach and outcomes*

* The team changed the design so the app servers no longer handle folio requests directly. Instead, they're using a Valet Key approach to limit access. This approach wouldn't have stopped the attack completely, but it would have kept the damage contained.
* They also added better input checks to clean up anything suspicious before it reaches the system.
* With stronger input filtering and a smarter design, they've reduced the risk of this kind of attack happening again.

## Proactively limit attack vectors

**Set up controls ahead of time to block common ways that attackers try to break in, like bugs in your code, weak network setups, or missing antivirus.**

Regularly scan your code, install security updates, keep software current, and run antivirus tools. These practices help reduce the ways that attackers can get in, and they help keep things running smoothly.

*Contoso's challenge*

* The system runs on Azure VMs (virtual machines) that use the latest Ubuntu images from Azure Marketplace. When each VM starts up, it installs some certificates, adjusts a few SSH settings, and loads the app code. But it doesn't use any antivirus or anti-malware tools.
* Azure Application Gateway fronts the solution, but it's only used as an internet gateway. The web application firewall (WAF) function isn't enabled currently.
* These choices leave the system exposed to potential risks, like vulnerabilities in the code or accidental malware installs.

*Applying the approach and outcomes*

* After talking with the security team in Contoso, the VMs are now enrolled in an enterprise-managed antivirus solution.
* The team also enables and fine-tunes the WAF function to block risky traffic, like SQL injection attempts, before it even reaches the app.
* Both the app and its platform now have stronger layered defenses to help keep the system stable and secure.

## Secure your recovery strategy

**Make sure your backup and recovery setup is just as secure as your main environment, including security controls and frequency of backup.**

You should always have a clean, safe version of your system ready to go in case something goes wrong. That way, you can switch over to a secure backup system and restore data without introducing any threats.

An ineffecient recovery process can slow down recovery, which can cause you to miss recovery targets. For example, a security problem like encrypted backup data that you can't decipher or corrupted backup data might slow down recovery.

*Contoso's challenge*

* The system runs in active-active mode across regions, and the team has a disaster recovery plan to help restore operations in worst case scenarios.
* Part of this plan involves sending backups to a third region in the United States.
* During a recent drill, they found out those backups were being stored in a system that wasn't checked often and didn't have strong security.
* All the backups have been infected with malware. If they had a real disaster at that time, they wouldn't have been able to recover successfully.

*Applying the approach and outcomes*

* The team invested time and effort to secure the backup location. They added stronger network and identity protections, and now backups are stored in a way that can't be changed or tampered with.
* After reviewing their security controls, the team finds that during the recovery process, the application runs without a WAF for a period of time. They change the order of operations to close that gap.
* The team is confident that the backups and the recovery process are much more secure and not easy targets anymore.

## Check your knowledge

1.

How did Contoso use security controls to respond to an attack that overwhelmed their system?

They adopted a design pattern that minimized the blast radius of similar attacks.

They blocked access to public-facing services.

They invested in a partner DDoS protection service.

They increased the number of virtual machines in their application.

2.

Which preventative measure can be used to limit attack vectors?

Monitoring resource health

Using an anti-malware solution

Enabling autoscaling on virtual machines

Using Azure Traffic Manager to block malicious traffic

3.

True or false: A recovery environment can have a relaxed security posture compared to the production environment.

True

False

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/6): Microsoft Azure Well-Architected Framework - Security

### Unit (6/7): Sustain and evolve your security posture

[Read in English](#)

# Sustain and evolve your security posture

| Hackers are always coming up with new methods, so your security approach needs to keep up. |
| --- |

Don't let your defenses get stale. Keep tuning your security operations so you can spot and handle problems faster. Try to align your improvements with industry best practices. That way, you're better prepared to catch problems sooner and contain and resolve them more effectively. You'll learn from past incidents to get better over time.

Make sure you're regularly checking how strong your security is, enforcing the right policies, and testing your protections to make sure they still work. It's important to keep improving and stay ahead of new threats.

**Example scenario**

Contoso builds data systems for pro rally car teams. Most of the system is embedded in the cars and gives real-time feedback to drivers. After each race, data about the track, weather, and car performance gets uploaded to the cloud for analytical processing. The cloud system uses Apache Spark in Azure Synapse Analytics to turn that data into reports that help teams evaluate and improve their performance. The system is already used by three of the top five race teams in the world.

These teams are very protective of their data. They want to know that Contoso is staying on top of security and ready to handle any new threats that could put their data at risk.

## Do threat modeling to find and resolve potential threats

**Analyze each part of your workflow and consider what could go wrong. Use an industry-standard methodology to classify the identified threats.**

Threat modeling helps you find and fix security threats before they become real problems. Analyzing your workload helps you put together a report that shows which attack paths are the most serious and helps you quickly find weak spots.

*Contoso's challenge*

* Even though they haven't had a security problem yet, the workload team doesn't have a clear way to check if all possible threats are covered by their current security setup.
* They realize that there's a gap in their security, and if something goes wrong, they might not be ready.

*Applying the approach and outcomes*

* The team brings in a security consulting specialist to learn how to do threat modeling.
* After their first exercise, they find that they have well-designed controls for most threat vectors, but there are some gaps:

  + One problem was in a data cleanup task that runs after Apache Spark jobs. It had two insider threat risks for data leaks.
  + An old system used by a race team that's no longer active still had access to sensitive race data.
* They've scheduled fixes for the next development cycle, including shutting down the old system.

## Test controls yourself

**Have security experts try to ethically hack your system occasionally to find weak spots. Regularly scan your infrastructure, code, and tools to catch any vulnerabilities before they become real problems.**

Running security tests that mimic real-world attacks, like penetration testing, helps you see if your defenses actually work.

Threats can sneak in during updates or changes, so it's smart to build vulnerability scanners right into your deployment process. That way, you can catch problems early and even block risky code from going live until it's fixed.

*Contoso's challenge*

* The threat modeling exercise helped the team find some gaps in their security setup. Now they want to make sure their fixes are strong and that nothing was missed.
* They've used open-source tools to test security and found it fun and useful. However, the team and stakeholders want to bring in security professionals to do thorough and rigorous testing regularly.

*Applying the approach and outcomes*

* The team contacts a well-known Microsoft partner that specializes in cloud security to talk about penetration testing.
* The workload team signs a Statement of Work for quarterly penetration testing, including one *white-box test* each year for extra confidence.
* The consulting team also helps the development team install anti-malware on dev boxes and the self-hosted build agents.
* Now, both the team and stakeholders feel a lot more confident that they're ready for potential threats.

## Get current, and stay current

**Ensure that your systems always run the latest updates and security patches. Keep checking how things are working by using audit reports, benchmarks, and test results to spot areas to improve. Consider automation where possible. Use smart threat detection tools that can spot problems as they happen. And every so often, check that your setup still follows Security Development Lifecycle (SDL) best practices.**

Keeping your security strong takes ongoing effort. By learning from real-world attacks and test results, you can stay ahead of attackers who are always finding new ways to break in. Automating repetitive tasks also helps reduce human mistakes that could create risks.

SDL reviews bring clarity around security features. They also help you keep track of your workload's assets and their security reports, which cover where they came from, how they're used, and any weak spots they might have.

*Contoso's challenge*

* The developers that write the Apache Spark jobs are hesitant to make changes. They don't think that it's necessary. But this means that the Python and R packages they bring into the solution are likely to get stale over time.

*Applying the approach and outcomes*

* After the workload team reviews internal processes, they realize that if they don't keep the Apache Spark jobs up-to-date, they could end up with unpatched components in their system.
* The teams use a new standard for the Apache Spark jobs that all technologies in use must be updated, along with their regular update and patch schedules.
* This method helps close the security gap and lowers the risk of the entire workload running outdated software. Plus, their PaaS and SaaS services help limit their exposure to this risk because they don't have to patch underlying infrastructure.

## Check your knowledge

1.

What type of exercise can help you identify gaps in your security controls?

Failure mode analysis

Health modeling

Intrusion detection and prevention

Threat modeling

2.

True or false: The workload team should handle all security testing.

True

False

3.

How did Contoso's old process for their Apache Spark jobs create risk?

The jobs weren't being monitored for successful runs.

The jobs were automatically run overnight when no one was able to monitor them.

The jobs weren't included in the update and patching process.

The jobs weren't being monitored for failed runs.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/6): Microsoft Azure Well-Architected Framework - Security

### Unit (7/7): Summary

[Read in English](#)

# Summary

In this module, you learned about the five key principles of the Security pillar in the Azure Well-Architected Framework.

Security threats are a constant reality for cloud workloads. That's why it's essential to design your system with security built in from the start. Focus on protecting your data and systems by using principles like Zero Trust and the CIA Triad. These practices help keep your workloads safe, even when something goes wrong.

## Learn more

To learn more about workload security, see the following articles:

* [Security design principles](/en-us/azure/well-architected/security/principles)
* [Design review checklist for Security](/en-us/azure/well-architected/security/checklist)
* [Security tradeoffs](/en-us/azure/well-architected/security/tradeoffs)
* [Cloud design patterns that support security](/en-us/azure/well-architected/security/design-patterns)

---


## Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

> **Context**: Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

### Unit (1/7): Introduction

[Read in English](#)

# Introduction

The Cost Optimization pillar in the Azure Well-Architected Framework helps you validate that your workload delivers a sufficient return on investment.

Designing an architecture is about supporting your business goals while being mindful of budget and return on investment (ROI). Start with these questions:

* Does your allocated budget actually support what you're trying to achieve?
* How are you spending money on your app and its operations, and where should you focus most?
* Can you get more out of what you already have, either by using it better or reducing what you don't need?

The concepts described in this module aren't all-inclusive of cost optimization in a workload, but they represent the core principles and some of their key approaches. For a complete overview of the Well-Architected Framework pillars, check out the [Well-Architected Framework](/en-us/azure/well-architected) as you start planning and designing your architecture.

Each unit in this module dives into one [design principle](/en-us/azure/well-architected/cost-optimization/principles) and three approaches for that principle. You can find examples of the approaches in each unit to see how they can be applied to real-world scenarios. The examples are all based on fictional companies.

---

> **Context**: Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

### Unit (2/7): Develop cost-management discipline

[Read in English](#)

# Develop cost-management discipline

| Build a cost-aware team culture. |
| --- |

Help your team get comfortable thinking about budgets, spending, and tracking costs. Cost optimization happens at different levels of the organization. So it's important to understand how your workload fits into the bigger picture and supports company goals and FinOps practices. Having visibility into how resources are organized and how financial policies are applied helps you manage your workload in a consistent, efficient way.

**Example scenario**

Contoso organizes and hosts trade shows. They want to improve how they sell tickets and decide to build a mobile app in-house. The following scenarios walk through how they go from idea to launch, with a focus on making smart cost decisions along the way. The web app is written in .NET, hosted on Azure App Service, and uses Azure SQL Database for its database.

## Develop a cost model

**Before you can track spending properly, you must build a basic cost model.**

A cost model gives you a clearer picture of what things might cost, like infrastructure, support, and setup. It also helps you identify what's driving those costs early on to estimate how changes in usage could affect your budget and revenue over time.

*Contoso's challenge*

* Contoso wants to build a mobile app to handle ticket sales for their trade shows, but they're not sure what it'll cost, especially because demand can spike.
* They plan to start small and grow, but without a cost model, it's tough to get funding or plan ahead.

*Applying the approach and outcomes*

* The team maps out different cost scenarios based on the resources they'd need and how usage might grow. They explore a few setups that could handle different traffic levels to get a sense of what their Azure costs might be now and later on.
* They combine rough estimates for infrastructure, team costs, and expected revenue to build a starting model.
* This model helps them predict costs over time as usage increases and gives them a tool that they can keep refining as they make more decisions.

## Set a realistic budget

**Make sure your budget covers everything that you have to include, like key features, support, training, and room to grow.**

After you set a budget, you can set spending limits and get alerts if you're about to go over budget for a specific resource or the whole project.

*Contoso's challenge*

* In this scenario, the app is in the design phase and Contoso picked out the basic resources that they need.
* Contoso needs to figure out their budget for the mobile ticketing workload.
* Without a solid budget, they risk running out of money, wasting it on things that they don't need yet, delaying the project timeline, or even putting the entire workload at risk.

*Applying the approach and outcomes*

* As the team refines their cost model, they come up with a confident budget that they can share with stakeholders.
* This budget gives their architect a clear financial target to design around. As more is learned about the implementation and the operations necessary, the workload team expects to need to renegotiate budget a bit so they leave a small buffer.
* The goal is to stay flexible but stick to the budget as closely as possible.

## Encourage upstream communication

**Encourage upstream communication from architects to application owners.**

When your organization makes budget adjustments, real-world learnings from production feedback are just as important as the numbers.

*Contoso's challenge*

* Contoso's mobile ticketing app is live and working well.
* After reviewing how it's being used, the team realizes that it could be more cost-efficient.
* Since project management and finance seem happy with the results, they're unsure if it's worth bringing up.

*Applying the approach and outcomes*

* The team is encouraged to treat the budget like it's their own and speak up to product management when they see a better way to meet the app's needs without sacrificing security, reliability, or performance.
* The workload team shares their ideas with stakeholders, and they talk about the pros and cons of making changes.
* The changes are approved, and the savings follow.

## Check your knowledge

1.

What modeling technique is used to predict total cost of ownership (TCO) in a workload?

A health model

A revenue model

A cost model

A budget

2.

What sets the financial limits for a workload?

A cost model

Training

Cost monitoring

A realistic budget

3.

How could the mobile ticketing workload team determine how doubling its user base affects the TCO?

Ask for more budget

Run the variation through the workload's cost model

Assume it's twice their current spend

Do nothing, the workload should scale automatically

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

### Unit (3/7): Design with a cost-efficiency mindset

[Read in English](#)

# Design with a cost-efficiency mindset

| Spend only what you need to get the most return on investment. |
| --- |

Every architectural decision affects your budget, such as whether you build or buy, what tools you use, or how you license and train. It's important to weigh those options and make trade-offs that still meet your app's needs without overspending.

**Example scenario**

Contoso Manufacturing runs a custom-built warehouse management system (WMS) that handles its four warehouses across South America. They want to update and move the WMS to the cloud. They're deciding between a lift-and-shift move of the current solution or a green field build with modern cloud tools. Leadership wants to keep costs under control, so the team needs a plan that maintains cost efficiency.

The WMS solution is a .NET application that runs on Internet Information Services (IIS) and uses SQL Server for its databases.

## Understand the full cost of your design

**Measure the total cost incurred by technology and automation choices, taking into account the impact on return on investment (ROI). The design must work within the acceptable boundaries for all functional and nonfunctional requirements. The design must also be flexible to accommodate predicted evolution. Factor in the cost of acquisition, training, and change management.**

Implementing a balanced approach that takes ROI into account prevents over-engineering, which might increase costs.

*Contoso's challenge*

* The engineering team at Contoso is excited to move their warehouse system to the cloud, just like other teams have done.
* They know the current app has some technical debt, so they're planning to rewrite much of the application code and switch to newer cloud-native tools.
* The engineering team wants to redesign everything into microservices and run it on Azure Kubernetes Service (AKS), which is a new and exciting platform for them.

*Applying the approach and outcomes*

* The team is excited about doing a significant redesign during the cloud move, but they know that they need to maintain the workload's ROI. So they must stick with tools that they already know and avoid major rewrites that require extra engineering team training.
* The workload team takes a practical approach to designing the system. They want it to be cost-effective, meet expectations, and avoid overcomplicating things. To keep the ROI in check and make the migration smooth, they decide to go with an equivalent solution in the cloud, such as Azure App Service.
* They establish a cost baseline that accounts for infrastructure, licensing, and operational costs, as well as less obvious factors like training for new platforms, rewriting legacy code, and managing change across teams. They gain a clearer picture of what's feasible within their budget, which confirms their decision of App Service as the more familiar, lower-risk path.
* During the migration, the team plans to clean up some of the technical debt that makes sense to tackle now. That way, after everything's running on Azure, they'll be in a better spot to keep improving the platform while still keeping the ROI in mind when making those choices.

## Refine the design

**Fine-tune the design by prioritizing services that can reduce the overall cost, don't need additional investment, or don't have a significant impact on functionality. Prioritization should account for the business model and technology choices that bring high ROI.**

You can explore cheaper options that might enable resource flexibility or dynamic scaling, or you might justify the use of existing investments. The prioritization parameters might factor in costs that are required for critical workloads, runtime, and operations, and other costs that might help the team work more efficiently.

*Contoso's challenge*

* The existing workload is hosted on a hyper-converged (HCI) appliance and the team's cost center is charged back for compute, network, and storage costs.
* The workload has deployed the preproduction and production environments on Windows virtual machines.
* GitHub Actions with self-hosted runners is used for running GitHub Actions jobs.

*Applying the approach and outcomes*

* After evaluating several cloud-native options, the team decides that moving the web components to App Service would provide Windows IIS application compatibility without significant changes and wouldn't require significant training.
* The team decides to continue using GitHub Actions with self-hosted runners, but they'll migrate to a virtual machine scale set with the ability to scale to zero nodes when they aren't being used.

## Design your architecture to support cost guardrails

**Set up cost limits in your architecture to keep spending within a safe range, and ensure that your cloud environment costs are kept under those limits.**

Enforcing limits helps avoid surprise charges and ensures that you only use what you actually budget for.

*Contoso's challenge*

* The current system doesn't have cost guardrails, but since it rarely changes, no one's pushed to add them.
* The HCI environment owners have set a resource cap, so the workload can't use more compute or storage than allowed.
* The team's worried that moving to the cloud could lead to unexpected costs, and they're not sure how to avoid that.

*Applying the approach and outcomes*

* The team learns how to use Microsoft Cost Management solutions.
* They plan to set scale limits for the App Service plans.
* They plan to set up a deny policy to block certain expensive virtual machine SKUs from being used.
* They plan to add automation to save on storage. Older or less-used data will automatically move to cheaper storage tiers like cold or archive. This kind of automation wasn't possible in their old HCI environment.

## Check your knowledge

1.

Which of these is one of the factors that you should take into account when measuring your workload's total cost?

The cost of marketing for the product launch

The budget forecast for the workload

The development team's salaries

The impact on ROI

2.

When fine-tuning the workload design for cost, which of these should you prioritize?

Achieving the highest possible resilience

Achieving the highest possible performance

Using services that are in preview

Using services that can reduce the overall cost of the workload

3.

How can the workload team keep the workload's Azure cost under control?

Deploy enough infrastructure to cover the workload's peak demand, with some buffer

Empower the operations team to shut down virtual machines that aren't heavily used

Enforce the use of multifactor authentication (MFA) for all users

Use Azure Policy to enforce the use of cost-efficient SKUs

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

### Unit (4/7): Design for usage optimization

[Read in English](#)

# Design for usage optimization

| Get the most out of your tools and operations. Make sure they meet both functional and nonfunctional requirements of the solution. |
| --- |

Different services come with different features and price points. After you pick a plan, don't let those features go to waste. Find ways to use them fully and get your money's worth. Also, keep an eye on your billing models. It's smart to check if there's a better billing model that fits how you're actually using the service.

**Example scenario**

Contoso University hosts a commercial off-the-shelf (COTS) system that helps faculty manage courses and lets students register. It's connected to a cloud-based education management system that they plan to fully switch to in a few years. For now, they want to optimize costs on the custom integration parts.

The technology solution of the COTS offering is generally treated like a black box, except for its database, which runs on Azure Database for MySQL. The custom integration is an Azure durable function that runs fanned out on a Standard Azure App Service plan that used to host the university's website, but doesn't anymore. The durable function is a Python app that uses Azure Storage. It syncs data every night from the MySQL database to the cloud-based API.

## Use the full value of your resources

**Buy only what you need, and use everything that you're paying for.**

Some resource SKUs come with built-in features for performance, security, or reliability. If you're paying for them, make sure you're using them. And if you don't need those features, pick a simpler SKU to save money.

*Contoso's challenge*

* The durable function runs on a Standard App Service plan that was originally sized for a public website, but that website has since been retired.
* The team never re-evaluated the SKU, so they're still paying for features and capacity that they don't use.
* They're unsure which features are actually needed for the integration workload.

*Applying the approach and outcomes*

* The team reviews the current App Service plan and concludes that the integration doesn't require the same level of scalability or performance and can be supported by a lower-tier configuration.
* They move the function to a lower-tier plan that still supports durable functions but costs much less.
* They also check their MySQL SKU and confirm that it's rightsized for the current workload.
* These changes help them reduce costs without affecting performance or reliability.

## Optimize your high availability design

**Prioritize deployment of active-active or active-only over active-passive models, as part of your recovery plan, if you already paid for the resources.**

If your design defaults to using active-passive models, you might have idle resources that could otherwise be used. Converting to active-active might enable you to meet your load leveling and scale bursting requirements without overspending. If you can meet your recovery targets with an active-only model, the costs of those resources can be removed completely.

*Contoso's challenge*

* The COTS application uses Azure Database for MySQL Flexible Server configured for same-zone high availability, which provides a standby server in the same availability zone as the primary server. They also have enabled automatic backups.
* The workload's recovery point objective (RPO) is relatively long at 12 hours, and the recovery time objective (RTO) is three hours during the school day.
* Based on previous recovery tests, the team knows that they can meet their RPO and RTO targets through automatic failover to the standby server. They have also tested recovering the database from a backup and they can meet the targets in this scenario.

*Applying the approach and outcomes*

* The workload team reevaluates the benefit of the high availability design versus the cost of the service being twice as much as a single instance.
* The team tests building a new instance and recovering a database from backup and they're satisfied that they will still be in compliance with their recovery targets, so they decide to eliminate the standby instance.
* The team updates the disaster recovery plan to reflect the new recovery strategy and realize the cost savings through the new configuration.

## Scale smart with demand

**Adjust capacity based on what you actually need.**

Instead of provisioning for peak usage all the time, scale up when demand increases and scale down when it drops. This approach keeps your costs aligned with real usage.

*Contoso's challenge*

* The integration function runs every night, but the App Service plan always stays active.
* They're paying for compute resources that sit idle most of the day.
* They haven't explored options for scaling down or pausing the service when it's not in use.

*Applying the approach and outcomes*

* The team configures the App Service plan to scale down during off-hours.
* They explore moving the function to Azure Container Apps or the Azure Functions Consumption plan, which can scale to zero.
* They also set up alerts to monitor usage and adjust scaling rules as needed.
* These changes help them align costs with actual usage and reduce waste.

## Check your knowledge

1.

Why did Contoso move their durable function to a lower-tier App Service plan?

To improve performance during nightly syncs

To enable support for multiple programming languages

To reduce costs while maintaining required functionality

To increase availability across multiple regions

2.

For cost efficiency, which high availability design should you avoid if you've already paid for the resources?

Active-active

Active-only

Active-passive

Passive-only

3.

What change did Contoso make to reduce idle compute costs for their integration function that only runs at night?

They moved the function to a Premium App Service plan for better performance

They configured the App Service plan to scale down during off-hours

They enabled geo-redundancy to improve availability

They added more instances to handle future growth

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

### Unit (5/7): Design for rate optimization

[Read in English](#)

# Design for rate optimization

| Boost efficiency without changing the design, reworking deals, or giving up any must-have features. |
| --- |

You don't always need to redesign or renegotiate to save money. Sometimes, you can make better use of what you already have. If you don't optimize existing resources and operations, you could be wasting money without seeing any real benefit.

**Example scenario**

Contoso's business intelligence (BI) team hosts a suite of GraphQL APIs so that different departments can access data without touching the databases directly. Over time, they've added versioning and now run everything through a single Azure API Management gateway on the Consumption tier.

Three Azure Kubernetes Service (AKS) clusters are behind the API Management instances:

* One runs a Windows node pool for APIs written in .NET 4.5.
* One Linux cluster for the APIs written in Java Spring.
* One runs a Windows node pool for APIs written in .NET Core on Linux. They inherited this cluster from a prior team.

These clusters are only used for the APIs and are now all managed by the BI team. It's not the cleanest setup, but it works, so they've left it alone.

The BI team is a cost center in the business, so they're looking for ways to optimize its rates to drive down operating costs.

## Combine infrastructure where it makes sense

**Try to run things in the same place, whether it's resources, workloads, or teams. Use services that help you pack more into less space. Consider any trade-offs, especially around security.**

When you pack more utility into fewer systems, you use less hardware and spend less on managing it all. That means lower costs and less complexity.

*Contoso's challenge*

* Contoso's team followed the Microsoft AKS baseline architecture. They run three clusters that each have three system nodes, so nine nodes total.
* They apply patches and updates to all clusters three times every month.

*Applying the approach and outcomes*

* After the team does testing, they decide to combine all the APIs into a single cluster with three user node pools while achieving the same performance and OS characteristics of their original cluster.
* They also consolidate to four nodes for their system node pool, saving the costs of five virtual machines.
* Now they only have one cluster to patch and update, which saves even more time.
* Next, they're looking at merging two Linux node pools into one to make things even simpler.

## Take advantage of reservations and other infrastructure discounts

**Optimize by committing and prepurchasing to take advantage of discounts offered on resource types that aren't expected to change over time and for which costs and utilization are predictable. Also, work with your licensing team to influence future purchase agreement programs and renewals.**

Microsoft offers reduced rates for predictable and long-term commitment to specific resources and resource categories. Resources cost less during the usage period and can be amortized over the period.

By keeping your licensing team aware of the current and predicted investment by resource, you can help them rightsize commitments when your organization signs the agreement. In some cases, these projections and commitments could influence your organization's price sheet, which benefits your workload's cost and also other teams that use the same technology.

*Contoso's challenge*

* Now that the team has consolidated onto one cluster, removing some of the excess compute and operational burden they previously absorbed, they're interested in finding additional measures to lower the cost of the cluster.
* Because the BI team is happy with the AKS platform, they plan on continuing to use it for the foreseeable future, and likely will even grow its usage.

*Applying the approach and outcomes*

* Because AKS is built on top of Azure Virtual Machine Scale Sets, the team looks into Azure reservations. They know the expected SKUs and scale units they need for the user nodes.
* They purchase a three-year reservation that covers the system node pool and the minimum instance count of nodes per user node pool.
* With this purchase, the team knows they're getting the best deal on their compute needs while allowing the workload to grow over time.

## Use fixed-price billing when practical

**Switch to fixed-price billing instead of consumption-based billing for a resource when its utilization is high and predictable and a comparable SKU or billing option is available.**

When utilization is high and predictable, the fixed-price model usually costs less and often supports more features. Using it could increase your ROI.

*Contoso's challenge*

* The API Management instances are all deployed as Consumption tier SKUs currently. After evaluating the APIs' usage patterns, they understand that the APIs are used globally and sometimes quite heavily. The team decides to analyze the cost differences between the current billing model and a fixed-price model.

*Applying the approach and outcomes*

* After performing the cost analysis, the team finds that migrating from Consumption to Standard tier will be a bit less expensive overall given the current usage patterns. As the services grow over the next year, the cost differences will likely become more pronounced. Even though the fixed-pricing model doesn't reflect the elasticity characteristics of the requests, sometimes prepurchased billing models are the right choice.
* As an added bonus, using the Standard tier allows the use of a private endpoint for inbound connections, which the team has been eager to implement for the workload.
* In this case, switching SKUs made sense for both utilization purposes and for the added benefit of the additional network segmentation that's possible with a private endpoint implementation.

## Check your knowledge

1.

Contoso consolidated three AKS clusters into one. What was one of the main benefits of this change?

Improved security through network isolation

Reduced patching and operational overhead

Increased API response times

Enabled multi-region failover

2.

When might it be a good idea to switch from consumption-based billing to a fixed-rate billing model?

Your workload is heavily used during weekdays and lightly used on weekends

Your workload is heavily used each morning and moderately used the rest of the day

Your workload is moderately used all day and night

Your workload is seasonal and is only heavily used for three months of the year

3.

Why did Contoso switch their API Management tier from Consumption to Standard?

The Standard tier offered better developer tools

The Standard tier allowed for private endpoints and was more cost-effective

The Consumption tier didn't support global usage

The Standard tier had unlimited scaling

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

### Unit (6/7): Monitor and optimize over time

[Read in English](#)

# Monitor and optimize over time

| Keep adjusting your spending as your workload grows and changes. |
| --- |

What was important yesterday might not be important today. As you learn more from running workloads in production, expect changes. Your setup, business needs, workflows, and even your team might shift. You might need to tweak how you build and release software. External factors might also change, like the cloud platform, its resources, and your agreements.

Keep an eye on how changes affect your costs. Check in regularly to see if your return on investment (ROI) is trending in the right direction, and adjust your goals or requirements if needed.

**Example scenario**

Contoso Air provides a baggage tracking solution for airlines. The workload is hosted in Azure and runs on Azure Kubernetes Service (AKS) with Azure Cosmos DB for its database and uses Azure Event Hubs for messaging. The workload is deployed in both the West US and East US regions.

## Track and monitor your spending

**Use a cost tracking system to regularly review how much you're spending on resources, data, and support. If you have underused resources, think about shutting them down, replacing them, or reworking them to be more efficient.**

Understanding where your money goes is the first step to controlling it. By tagging resources, classifying expenses, and setting up alerts, you can track spending across teams, services, and environments.

This visibility helps you catch unexpected charges early, support showback or chargeback models, and make smarter decisions about where to cut or invest.

*Contoso's challenge*

* The workload team has always stayed under budget, so reducing costs hasn't been a focus.
* But next year, they're planning to boost the workload's reliability, which means higher Azure costs. That could push them over budget, so they're thinking about asking for a bigger budget to cover it.

*Applying the approach and outcomes*

* Before the team asks for more budget, they decide to take a closer look at their current Azure and support costs to see if there's any room to save. They dig into the cost breakdowns by resource, resource group, and tags by using their cost tracking system. They find unexpected spending.
* The team finds some virtual machines (VMs) still running that were used for an old build system that they don't need anymore. There's also old data sitting in Azure Storage that could be moved to a cheaper tier. On top of that, they're paying for a support contract that includes consulting hours, but they haven't been using them.
* The team optimizes their Azure costs by deleting the unused VMs and moving the old data to Archive storage. They begin working more closely with their cloud provider to make good use of their consulting services.
* They add a recurring task to their backlog to regularly review and optimize their workload costs going forward.

## Tune your workload continuously

**Continuously adjust architecture design decisions, resources, code, and workflows based on ROI data.**

Cloud environments evolve, and so should your architecture. Review your metrics, performance, billing, and feature usage regularly. You might find small tweaks that save money and make things run smoother. Even small adjustments can add up to big savings over time.

*Contoso's challenge*

* Since the team has stayed under budget historically, they haven't looked at other ways to do things. Instead, most of their planning focused on building new features.
* But after finding waste during their first cost review, they decided to take a closer look at the rest of their setup to find more ways to optimize.

*Applying the approach and outcomes*

* The team realizes that they're putting too many resources into low-priority flows. They can scale back on the throughput without disrupting performance. Instead of over-preparing for peak times, they'll switch to a queue-based load leveling system.
* They also notice that their compute platform now includes a new feature in their chosen SKU that replaces some of the authentication code. Using this feature means less code to maintain and test.

## Optimize your cloud environment continuously

**Make it a habit to regularly check for unused resources or old data in your cloud setup and remove them. Over time, these components that were once useful can stick around and quietly accrue costs. Keep your environment optimized to help keep things efficient and save money.**

Shutting down resources that you're not using and deleting data that you don't need frees up budget for more important work.

*Contoso's challenge*

* Over the past year, the team created several temporary environments for testing new features and running performance experiments. Many of these environments were never cleaned up.
* They discovered multiple Event Hubs namespaces and Azure Cosmos DB containers that haven't received any traffic in months but are still incurring storage and throughput costs.
* Old baggage tracking data from previous airline partners is still stored in hot-access tiers, even though it's no longer needed for operations or compliance.
* The team lacks a regular process for identifying and removing unused resources, so clutter continues to build up unnoticed.

*Applying the approach and outcomes*

* The team sets up a monthly cleanup routine that includes tagging resources with expiration dates and reviewing usage metrics to flag idle services.
* They decommission unused AKS node pools, delete inactive Event Hubs, and consolidate Azure Cosmos DB containers where possible.
* For historical baggage data, they implement lifecycle policies to automatically archive or delete data based on age and access patterns.
* They also review their resource SKUs and downgrade services that are over-provisioned.
* These actions help them reduce unnecessary spend, improve operational efficiency, and keep their cloud environment clean and manageable.

## Check your knowledge

1.

What types of Azure costs in your cost tracking system can you potentially optimize?

Hardware support agreements

Cloud consulting services

AWS compute costs

Azure storage costs

2.

Which aspect of your workload should you not consider refining based on ROI data?

The workload's architecture design

Your workload's flows

Your workload code

Your workload's functional and nonfunctional requirements

3.

What change did Contoso make to reduce unnecessary compute usage without affecting performance?

They upgraded to a higher compute SKU to handle peak loads

They switched to a queue-based load leveling system

They added more VMs to their AKS cluster

They enabled geo-redundancy for all services

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (4/6): Microsoft Azure Well-Architected Framework - Cost Optimization

### Unit (7/7): Summary

[Read in English](#)

# Summary

In this module, you learned about the five key principles of the Cost Optimization pillar in the Azure Well-Architected Framework.

A cost-optimized workload isn't necessarily a low-cost workload. There are significant trade-offs. Quick fixes might save money short-term, but for long-term savings, you need a solid plan. It should include prioritization, continuous monitoring, and repeatable processes that focus on optimization.

As you prioritize business requirements to align with technology needs, you can adjust costs. But expect trade-offs in areas like security, scalability, resilience, and operability. If the cost of addressing the challenges in those areas is high and these principles aren't applied properly, you might make risky choices in favor of a cheaper solution. These choices can hurt your goals or reputation.

## Learn more

To learn more about workload cost optimization, see the following articles:

* [Cost Optimization design principles](/en-us/azure/well-architected/cost-optimization/principles)
* [Design review checklist for Cost Optimization](/en-us/azure/well-architected/cost-optimization/checklist)
* [Cost Optimization tradeoffs](/en-us/azure/well-architected/cost-optimization/tradeoffs)
* [Cloud design patterns that support cost optimization](/en-us/azure/well-architected/cost-optimization/design-patterns)

---


## Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

> **Context**: Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

### Unit (1/7): Introduction

[Read in English](#)

# Introduction

The Operational Excellence pillar in the Azure Well-Architected Framework helps ensure that your workload supports responsible development and operations.

The Operational Excellence pillar focuses on using DevOps practices to keep workloads running smoothly. It lays out clear processes for development, monitoring, and release management to help teams stay aligned and follow consistent workflows. The main goal is to reduce variation, avoid human errors, and minimize disruption to customers.

To assess your operational health, start with these questions:

* Are you running your operations in a consistent, reliable way?
* Can customers use the system in a stable and expected way?
* Are you learning from experience and data to keep getting better?

When no one clearly owns or leads workload operations, things can get messy fast. Teams might fall back on high-effort, low-impact methods that don't deliver great results. And that approach usually leads to a poor user experience. These quick fixes might work for now, but real long-term improvements come from regularly reviewing how things are going and making smart, strategic changes.

The concepts described in this module aren't all-inclusive of operational excellence in a workload, but they represent the core principles and some of their key approaches. For a complete overview of the Well-Architected Framework pillars, check out the [Azure Well-Architected Framework](/en-us/azure/well-architected) as you start planning and designing your architecture.

Each unit in this module dives into one [design principle](/en-us/azure/well-architected/operational-excellence/principles) and three approaches for that principle. You can find examples of the approaches in each unit to see how they can be applied to real-world scenarios. The examples are all based on a fictional company.

---

> **Context**: Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

### Unit (2/7): Embrace DevOps culture

[Read in English](#)

# Embrace DevOps culture

| Help development and operations teams work better together by encouraging collaboration, shared responsibility, and ownership, so they can keep improving how their systems and processes run. |
| --- |

DevOps is all about bringing together people that have different skills and perspectives to work toward a shared goal. Instead of keeping knowledge siloed, teams should create a space where everyone learns from each other. Sharing tools and responsibilities can also help stretch limited resources further.

A strong DevOps culture thrives on shared responsibility. Development and operations teams should be on the same page about goals and priorities, and always keep the customer in mind. Development teams should involve the operations team in the feedback loop so other teams can also benefit from improvements. And in return, operations teams should support development teams by sharing helpful insights and resources that make it easier to reach business goals.

DevOps helps make everyday operations smoother and less stressful. To get the most out of DevOps, teams should use technology to streamline their processes and create a culture where open communication is the norm.

DevOps makes it clear who's responsible for what. No matter where the app runs, the workload team is responsible for its performance and reliability.

**Example scenario**

Contoso's human resources (HR) department is kicking off a project to develop a new line-of-business (LOB) app for their department's internal use. The app is currently in the planning phase. No design or implementation work has started yet.

## Collaborate efficiently

**Use common systems and tools so that everyone can easily communicate and track progress.**

Common tools and processes help everyone stay in the loop. Both development and operations teams can see what occurs across various environments, including what's working, what's not, and what needs attention.

If an incident occurs, teams already know about the existing escalation paths.

A shared backlog clearly lays out the next task, such as working on new features or fixing bugs.

*Contoso's challenge*

* Contoso has three technical teams, development, test, and operations teams, to development and maintain the new app. Right now, they all use different tools to communicate and track work.
* Historically, each team has selected their tools of choice. For internal messaging, some teams use Slack or Microsoft Teams. To track tasks, some teams use Azure DevOps or Excel. Each team uses a different document repository to share knowledge and incident response procedures.
* In past projects, the overall technical organization had a tough time communicating and working together because everyone was using different tools. Moving forward, Contoso HR wants to boost productivity and avoid the kinds of slowdowns that they've seen before.

*Applying the approach and outcomes*

* Technical leads got together with the project sponsors to choose the standard tools that will be used going forward. The group chose Azure DevOps to manage their backlog, code repository, and deployment pipeline. They chose Teams for communications and collaboration.
* When everyone uses the same tools, it's easier for the development, operations, and test teams to stay on the same page about what's happening, like environment status, project problems, and team achievements. Plus, if something goes wrong, everyone knows exactly where to go to find the escalation steps.
* A shared backlog makes it easier for everyone to plan together and stay focused on what matters most, whether that's building new features or fixing bugs.

## Embrace continuous improvement

**Encourage a mindset of continuous learning and experimentation throughout the development cycle. Make it easy for teams to share knowledge and keep documentation handy for future use. And when something goes wrong, hold a blameless review to understand what happened and how to improve.**

Trying experiments, like A/B testing or building proofs of concept, is a great way to spark new ideas without spending a lot.

Share knowledge through collaboration to help the team get better at design approaches, tooling, and processes.

And after a project wraps up, doing a quick retrospective helps spot ways to improve and gives the team a chance to celebrate success.

*Contoso's challenge*

* The team wants to make it easier to share information and work together by keeping all project documents in one easy-to-find place. So if a new developer joins the team, they can get up to speed quickly.
* Contoso HR also wants to make sure that when something goes wrong and affects the app's availability, the lessons learned are shared across the whole technical organization to help prevent it from happening again.
* To avoid past mistakes with the app's user experience, the team wants to take a more agile approach. They want to get real feedback from users and adjust as they go.

*Applying the approach and outcomes*

* The team sets up a wiki in Azure DevOps to keep everything in one place, including design specs, operational procedures, incident response plans, and retrospective outcomes.
* After each incident or development cycle, they do a blameless retrospective and add what they learned to the wiki. It's been a great way to find areas to improve and reflect on the progress that they've made.
* For the new app's user experience, the team is taking an exploratory approach. They're using A/B testing to try out different ideas from the UX consultants and using real user feedback to make smart, data-driven choices.

## Codify development and operations procedures

**Set clear standards for how development and operations should be done, and check in on them regularly to make sure they still make sense. These procedure should include everyday tasks, emergency plans, tool choices, monitoring, training, and even communication with stakeholders and customers. Be clear and intentional about the decisions you make.**

Clear standards make things run more smoothly and help the team scale. Reviewing them regularly is a great way to figure out what could be better.

Run regular emergency drills so the team's ready for emergencies and recovery.

Focus on doing things right and having good checks in place to catch problems early and avoid risks.

*Contoso's challenge*

* One thing that's slowed the development team down in the past is not having consistent standards in the codebase. Without shared naming conventions or common patterns, it's harder for team members to understand each other's code, which hurts productivity.
* If operations doesn't have a clear, documented way of doing things, people end up using different methods to get the same job done, which can lead to confusion and inefficiency.
* After seeing good results from other DevOps improvements, Contoso HR is ready to tackle these problems next in the upcoming development cycle.

*Applying the approach and outcomes*

* During the development cycle, the team gets together to agree on a set of coding standards. They write down their decisions and start using them in code reviews and tools. They're focusing on things like formatting, naming, error handling, version control, and security. They plan to pay close attention to quality metrics and reports in Azure DevOps to see how these changes affect productivity and code quality. They can show the value of these DevOps improvements to leadership.
* The operations team is also using this time to update and expand their documentation about how they handle day-to-day tasks and troubleshooting. They're putting everything in the team wiki so it's easy to find and everyone's working from the same place. This practice should save time and reduce confusion going forward.

## Check your knowledge

1.

What's an advantage of operations and development teams using a common set of tools?

Reduces the need for monitoring and alerting

Allows teams to stay informed and in sync, which reduces problems with collaboration and communication

Reduces the need for automation

Reduces the amount of required security controls

2.

Which example builds a continuous learning and experimentation mindset?

Conducting blameless reviews after incidents

Separating document repositories for operations and development teams

Making code reviews optional for all deployments

Letting new hires choose whether they want to do onboarding or not

3.

True or false: Contoso suffered from a lack of standardization in their toolset.

True

False

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

### Unit (3/7): Establish development standards

[Read in English](#)

# Establish development standards

| Optimize productivity by setting clear development practices, enforcing quality gates, and tracking progress and success through systematic change management. |
| --- |

The development team is in charge of sorting out workload problems before release, and they aim to do it with as little friction as possible. It's important to keep things efficient and move quickly from coding to testing. Implement effective and right-sized processes to plan technical work, keep things consistent, and make sure everyone, both the team and stakeholders, is aligned.

**Example scenario**

Contoso Ticketing is a small startup that provides a ticketing line-of-business (LOB) SaaS solution for mid-sized companies. Getting new customers set up can be tricky because it often involves customizing the product and other custom development to integrate the product with the customer's setup. The implementation team uses Azure DevOps to collaborate and deliver work, but they don't follow a formal development process.

## Adopt industry standards for development

**Use an industry standard software development methodology that fits your team and workload. Keep a shared backlog so everyone is in sync.**

A well-known development method helps set the pace for the project and gives everyone clear roles and expectations.

When the whole team tracks work from the same list, it's easier to prioritize and stay organized, which makes it more likely that the project finishes on time.

These methods also help manage risks. Regular milestone check-ins give developers a chance to catch and fix problems early, before they turn into bigger problems.

*Contoso's challenge*

* The company's main product is getting more popular, and now the integration team is juggling more customer projects than ever. To keep up, they've had to grow the team.
* With more people and no formal processes in place, things have gotten a bit messy. Communication isn't always clear, meetings aren't very productive, and development cycles are infrequent and unscheduled. Several onboarding projects are now running behind, and leadership has asked the team to make changes to get things back on track.

*Applying the approach and outcomes*

* To help fix the problems they've been facing, the team decides to start using a Scrum methodology, which is a popular agile framework for software development.
* Scrum gives the team a clear structure to follow, with defined roles, events, artifacts, and rules, regular check-ins, and a shared backlog. They use Azure Boards to maintain a backlog. Working in short sprints helps everyone stay aligned and deliver value to customers more consistently.

## Shift left for testing

**Use quality assurance processes to make sure testing starts early in the development process. In your test plans, include everything, like app features, infrastructure, and data-related tasks, that's part of feature releases or updates.**

Treat artifacts as unchangeable after they move through environments. As an artifact passes through each quality gate, teams gain increasing confidence that it's reliable and ready for production.

Where practical, automate routine checks.

Quality assurance ensures that everything works the way it should, both functionally and behind the scenes, so customers have a great experience and teams can move forward with confidence.

*Contoso's challenge*

* The workload team uses both automated and manual testing, but they don't test aspects like performance, security, and usability. And their code deployment isn't fully automated across environments, which can lead to inconsistencies and surprises.
* With more customers and complicated onboarding, their testing struggles have gotten worse. Bugs are occurring more often, there's a lot of rework, and customers aren't too happy.

*Applying the approach and outcomes*

* The workload team is improving how they test and deploy code to make pipelines more reliable and consistent.
* They've started writing test plans for each feature or customization, covering both what the feature does and how well it performs. They're using Azure DevOps to keep track of test cases, data, and results. They also added quality checks in their deployment pipelines to verify the quality of the code, configuration, and deployment before moving code to the next environment.
* Since making these changes, they've seen fewer failed deployments, fewer bugs in production, and happier customers. Things are running smoother and faster now.

## Measure development efficiency

**Report progress and trends to measure efficiency. Track and report on trends in bugs, failed updates, deployment times, and feedback loops to drive improvements in your development practices.**

*Contoso's challenge*

* The workload team recently rolled out several changes to make customer onboarding better and more predictable. But right now, it's tough to tell how much of a difference those changes are actually making. There's no reliable data or metrics to show how much quality and predictability have improved, or which updates are making a real difference.
* To keep making smart decisions and focus efforts where they count, the company needs a better way to measure and share the impact of these process improvements.

*Applying the approach and outcomes*

* The team decides to start using the reporting tools in Azure DevOps, a service that they're already using, to help track improvements over time and figure out where to focus resources going forward.
* They start by making use of several out-of-the-box reports:

  + Velocity reports
  + Cumulative flow diagrams
  + Bug trends, including how many bugs are created, resolved, and closed over time, and how they affect quality metrics
  + Deployment stats, including how long it takes to deliver software from code to production and how it compares to targets and benchmarks
* The team also plans to develop custom reports by using the Azure DevOps dashboards and Power BI Analytics in the near future.

## Check your knowledge

1.

Which industry-standard tool can you use to maintain a backlog?

Excel

Azure Boards

Azure Pipelines

Azure SQL Database

2.

Which strategy can help you improve your development velocity and efficiency?

Performing all QA testing at the end of the development cycle

Relying on customer reports to identify bugs

Deploying large and infrequent changes

Testing early and often in the development cycle

3.

How did Contoso determine which recent process changes had the greatest impact on improving quality and efficiency?

They used the reporting features in Azure DevOps to help track improvements over time.

They timed how long it took to complete each step in their development process.

They asked their customers to rate their satisfaction with the product.

They took an internal survey to see how their developers felt about the changes.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

### Unit (4/7): Evolve operations with observability

[Read in English](#)

# Evolve operations with observability

| Get a clear view into the system, get insight, and make data-driven decisions. |
| --- |

Build a culture where the team is always looking to improve quality by monitoring workloads and considering all pillars of the Azure Well-Architected Framework. Give the team and stakeholders the data that they need, like stats, trends, and insights, so they can make smart decisions, whether it's for quick fixes or long-term planning. Use what you learn from the data to keep getting better.

Operations that are designed for observability help you stay ahead of problems, maintain quality and security, plan for growth, and manage the product more effectively.

One key part of monitoring is health modeling, which helps you find problems before they turn into big incidents that affect customers. Efficient monitoring means less time reacting to problems and more time improving the experience.

**Example scenario**

Contoso built an internal web app called Contoso Real Estate to help new hires and employees who are relocating. It lets people search for and book short-term housing during their move. The HR team also uses the app to assist with the relocation process.

The app is live and fully hosted in Azure. It's built on microservices by using Azure Container Apps, and it also uses Azure Functions, Azure Database for PostgreSQL, Azure Blob Storage, and Azure Monitor.

## View your workload through telemetry

**Capture telemetry from application code that connects the key steps in how it runs, so you can see the full picture from high-level trends to detailed actions.**

Prioritize actions based on how serious the problem is, and understand the details to figure out the context. This information is crucial for troubleshooting purposes.

*Contoso's challenge*

* After a recent update to the Contoso Real Estate app, users are reporting that there's a problem where the search page sometimes shows a blank screen or a generic error message. It doesn't happen every time, and usually refreshing the page or trying the search again fixes it.
* When the team checked the logs for the search microservice, they noticed more errors, specifically timeouts when trying to connect to the Azure Database for PostgreSQL. But they can't tell if those errors are the same ones causing the problems that users are seeing on the front end.

*Applying the approach and outcomes*

* The development team decided to expand the logging in both the web app and the core microservices to figure out what's going wrong. For the search feature specifically, they're now logging the search terms, time of the request, client IP address, and the username tied to the search. This extra information should help them connect the dots across different parts of the system.
* This change helped the team confirm that the root cause of the user problems was database query timeouts that weren't being handled properly in the latest app update. After they figured that out, fixing it was pretty straightforward.
* The team is now designing a new approach, using OpenTelemetry, to build a more complete distributed tracing solution that covers all solution tiers.

## Visualize monitoring data in dashboards

**Gather and visualize data in dashboards to show monitoring data that's specific to your audience and keeps the bigger picture in mind. Use situational dashboards to highlight key information and give stakeholders insight. Use operational dashboards and workbooks that have drill-down capabilities for operator activities like incident response. Frequently refresh the dashboards and provide fine details.**

You can use visualizations to analyze trends, track against business targets, and manage incidents.

Dashboards that are tailored to the interest of the customer are easier to understand and help teams catch problems and take action faster.

*Contoso's challenge*

* The workload team gathers telemetry data from across all solution tiers into a single Log Analytics workspace that everyone can access, including development and operations teams and other stakeholders. But actually working with that data isn't easy. It's complicated and clunky, which makes it frustrating for team members who are trying to separate background noise from actionable data.

*Applying the approach and outcomes*

* The team embarks on an effort to gather and visualize data by using dashboards. Each dashboard is tailored to a specific audience:

  + For stakeholders, the dashboards focus more on the big picture, like overall solution health, number of users, searches, and reservations. It provides a clear view of how the solution performs from a business perspective.
  + For the operations team, the dashboards and workbooks go deeper, with more detailed data and the ability to drill down into specific areas. These dashboards help with troubleshooting, incident response, and day-to-day monitoring.
* The dashboards enable users to analyze trends, track business targets, and manage incidents more effectively. Each dashboard has data that's more relevant to its intended audience and is driven by their interests and needs.

## Design a robust alerting strategy

**Make alerts actionable by sending them to the right people, with clear descriptions and severity levels. Include information from different sources so it's all in one place, and track anything that doesn't align with business goals.**

Trigger alerts only for incidents that need action, and aim for proactive alerts that help you fix problems before they become a total failure. A good alert system should tell you what's wrong, how serious it is, and give just enough information to make things clear and actionable. Then the team can jump straight into fixing problems without wasting time.

*Contoso's challenge*

* Contoso uses Azure Monitor to send alerts to the operations team when something goes wrong. However, the team currently receives too many alerts that are irrelevant, unclear, or redundant. This causes alert fatigue. The team is missing important alerts and productivity is slowing down.
* There have also been some situations of outages that could have been prevented or minimized if an alert gave everyone a heads up. For example, there have been occasions in which gradual slow-downs in the database query processing time have resulted in outages. If the team had smarter alerts that flagged these slow-downs earlier, they might have been able to step in before the system failed.

*Applying the approach and outcomes*

* The operation team launches a cleanup effort to get rid of all the low-priority alerts that are just adding noise. Only critical and actionable alerts are allowed to remain active. They're also reviewing the remaining alerts to make sure they give enough context so that the team can fix the problem without needing more information.
* They take the opportunity to set up new proactive, actionable alerts that will enable them to take action before a failure happens. For example, they added a new alert to notify the database administrators as soon as a steady slowdown in database query performance appears.
* Next up, they're exploring ways to automate responses to common alerts, like the database slowdown.

## Check your knowledge

1.

How did Contoso identify the root cause of the blank pages and generic errors that some users were experiencing?

The team asked the users to provide more information about the errors that they were seeing.

The team added deeper monitoring to the application.

The team performed chaos testing.

The team asked the operations team to reproduce the problem.

2.

What's a good way to design monitoring dashboards?

Build a single dashboard that provides all the information that anyone might need.

Build a dashboard that provides all the information that anyone might need, but allow users to filter the information to only what they need.

Build dashboards that are specific to each team that needs data about the workload.

Build custom dashboards for each user.

3.

True or false: Alerts should mostly be informational.

True

False

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

### Unit (5/7): Automate for efficiency

[Read in English](#)

# Automate for efficiency

| Replace repetitive manual tasks with software automation to get tasks done faster, more accurately, and with less risk. |
| --- |

The workload might have processes that involve team members doing mundane, repetitive, and time-consuming tasks that don't actually need human intellect. If they happen often, they can take up a lot of time, especially as the workload grows. Plus, manual steps usually mean more chances for mistakes.

Automating those tasks saves time, reduces effort and costs, and helps avoid errors.

**Example scenario**

Contoso University built a web app that's live in Azure and supports online learning for students and faculty.

It's built on Azure App Service, Azure SQL Database, Microsoft Entra ID, Azure Key Vault, and Azure DevOps.

## Automate flows

**Evaluate all workflows based on complexity, effort, frequency, accuracy, timeliness, and lifespan. Use that information to figure out which workflows are worth automating. Start with the workflows that'll give you the biggest payoff. Remove any workflows that don't serve a good purpose. Or make sure they're actually worth the time that people spend on them.**

By doing this approach, you free up your team to focus on higher-value work, boosting both productivity and consistency.

Keep a list of your workflows to ensure that you automate the right tasks. And remove unnecessary tasks to keep your workload simpler and reduce the chance of mistakes.

*Contoso's challenge*

* Contoso University's team is looking for ways to improve the operations process by automating manual tasks that are repetitive, time-consuming, error-prone, or low-value. Automation could free up some of the team's time and resources for more strategic work, improve the quality and reliability of the service, and potentially reduce cost.

*Applying the approach and outcomes*

* To kick things off, the team pulled together a list of manual tasks that might be good candidates for automation. Then they went through the list by using criteria like how complex the task is, how often it happens, how accurate and timely it needs to be, and how long it'll be around. They figured out which tasks to tackle first. They also looked at whether it made more sense to buy an automation tool or build something custom in-house for the long run.
* After the team goes through the analysis, they decide to focus on automating user account management. It's a common task that includes setting up new accounts when students register, resetting passwords, and removing accounts when someone leaves.
* By automating many of the user account tasks, the team freed up enough time to finally start other operational improvements that had been on hold.

## Design for automation

**Set up your workload components so they're ready for automation from the start.**

If you skip automation when designing your system, you're setting yourself up for repetitive tasks, slower progress, and technology debt down the line.

*Contoso's challenge*

* The app has a rich, interactive UI with several animations and moving parts. Since day one, the development team has been testing everything manually. They haven't used any automated UI testing tools.
* Lately, the team has been trying to automate their UI testing, but it hasn't been smooth. Some of the UI pages are too dynamic and unpredictable, and there's no reliable way to identify some of the fields that the test cases need to interact with.

*Applying the approach and outcomes*

* The team decided to make their UI easier to test and more accessible. They're taking it step by step and fixing up each page as they build out the test cases.
* As they work through each page, the team's making sure every field has a unique identifier so the test automation tools can find them easily. They're also following accessibility best practices, like using proper HTML tags, labels, and making sure all elements work with keyboard navigation. It's making the UI easier to use and test.
* As the automated tests get built, they're added to the daily test suite, so every new build gets checked automatically. These checks help speed up releases to production, improve quality, and reduce development costs.

## Ensure that automation is well-architected

**Treat automation like a key part of your workload. It's not just a nice-to-have feature. Make sure it can scale as your workload grows. And since it's such a core piece, it should follow the same best practices as the rest of your system, like the five pillars of the Well-Architected Framework.**

Build your automation with security and reliability in mind. Following best practices helps you avoid messy, scattered implementations. As long as your automation stays functional and secure, your workload can keep running smoothly.

*Contoso's challenge*

* The workload has a dedicated environment just for load and performance testing that's set up to closely match production. To keep things realistic, every Monday the team resets the environment and loads in a fresh copy of the production database, with all sensitive user data anonymized and masked.
* The database loading script was written by a former developer who didn't document it well or follow other best practices. The script runs slowly and doesn't handle errors or failures gracefully.
* Now that the production database has grown, the script takes even longer and fails more often. That's been holding up test runs and causing delays in the development schedule.

*Applying the approach and outcomes*

* The team decides it's time to give this tool a fresh start so it lines up with standard development practices in the main app. They'll be using reliable, modern development practices, like strong security and smart error handling.
* Performance got a boost, and the functionality was redesigned to make sure it runs with consistent timing no matter how big the production dataset is.
* The team treats the automation with the same level of care as the core application codebase, and follows the Well-Architected Framework principles and recommendations. This approach made their workload more reliable, secure, and efficient across performance, cost, and operations.

## Check your knowledge

1.

Which factor can be excluded when evaluating your workflows for automation?

The frequency that the task is performed

The complexity of the task

How accurately the task is performed by humans

The documentation available for the task

2.

How did Contoso approach the automation of their UI testing?

They used a partner tool to automate the UI testing.

They modified their UI components to better support automation.

They abandoned the idea of automating UI testing.

They wrote new tests that were more automation-friendly.

3.

How should you think about automation in the context of your overall workload?

The automation should meet the same standards as the rest of the workload for all Well-Architected Framework pillar areas.

The automation should be considered a separate workload and should be maintained independently.

The automation is an inconsequential part of the workload.

All automation code should be maintained in a separate repository from the workload code.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

### Unit (6/7): Adopt safe deployment practices

[Read in English](#)

# Adopt safe deployment practices

| Put guardrails in place during the deployment process to reduce the impact of errors or unexpected conditions. |
| --- |

Set up an automated, modular deployment process so everything rolls out the same way every time. When you apply safe practices early, like in testing, monitoring, and versioning, you build confidence in production and make it easier to recover if something goes wrong.

**Example scenario**

Contoso Air has developed a web application that allows customer to book flights directly. The app has been running in production for over a year.

The app is fully deployed in Azure and is built on Azure App Service, Azure Cosmos DB, Azure Functions, Azure Logic Apps, and Azure Service Bus.

## Deploy infrastructure through code

**Use infrastructure as code (IaC) to define the repeatable aspects of the supply chain that are production ready. Prefer declarative approaches over imperative methods.**

Declarative IaC tools are built to make automation and reuse easy. They let you shift infrastructure setup from individuals to tools and pipelines, so actions get done the same way every time, with fewer mistakes.

Fewer technology options also reduce variance in tooling, make it easier to see configuration drift, and simplify maintenance. If you pick tools that match your team's existing skills, it's easier for everyone to get on board.

*Contoso's challenge*

* The Contoso Air workload team uses automated build and deployment pipelines, but they usually have to step in manually during the process to tweak and check different configuration settings.
* Because of all that manual work, deployment errors happen often. Every release is a stressful, disruptive event for the whole team. And when a deployment fails, rolling back isn't easy either.

*Applying the approach and outcomes*

* The team set aside time to automate the configuration changes as part of the deployment and to add the new functionality into the existing deployment pipelines.
* Configuration settings for each environment are now stored in separate JSON files, which are saved in source control so they're easy to track. Any settings that are considered secrets are stored in secret vaults, with one set up for each environment.
* Every change is now logged during deployment, providing full traceability to help with troubleshooting and audits. The team also adds automated tests to the pipeline to check that configuration changes are working as expected.
* Next, the team plans to fully automate rollbacks to make the process even smoother.
* As a result of the new automation, deployments have been more reliable and predictable, and team morale has gone up too.

## Deploy small, incremental updates at a regular cadence

**Divide work into small, manageable updates that can be developed and deployed frequently.**

Smaller updates are easier to test and less risky. If an error occurs, it's easier to find and fix. Releasing several changes at once can cause bigger problems and make it harder to figure out what went wrong.

*Contoso's challenge*

* The team used to do major releases every three to four months, which made it tough to validate everything properly. With so many moving parts, troubleshooting was a real challenge.
* There were several rough releases that needed hot-fixes midstream or had to be rolled back entirely.
* Each release turned into a situation that required everyone's help. They were very stressful and draining for the whole team, which really took a toll on morale.

*Applying the approach and outcomes*

* After the latest problematic release, stakeholders asked the team to rethink how they handle deployments. The team decided to shift gears and go with smaller, more frequent changes. Each release will now focus on just one, or a few closely related, updates that get thoroughly tested as they move through the lower environments.
* This change has made releases more efficient, and quality has increased. It's easier to validate each release, and tracking down problems is a lot simpler.
* A steady rhythm of predictable releases has really helped restore team morale and confidence. Users are seeing the benefits too, with fewer disruptions and quicker access to new features.

## Use a progressive exposure approach

**Roll out updates gradually and with care. Use deployment models that let you slowly ramp up starting with just a few instances or customers, so you can make sure updates work smoothly before going all in.**

Test each update in a controlled way so you can catch and fix problems early in production. This practice help you avoid pushing out a faulty update that could affect all your customers.

Test whether the update is backward and forward compatible to see if it works well with other versions.

*Contoso's challenge*

* The team is seeing some great benefits from switching to smaller releases. They're spending less time managing deployments and feeling motivated to keep pushing for improvements in how they run processes.
* But as they try out new features, not everything has landed well. Some changes have confused users or led to more support calls because of steep learning curves.
* Now they're thinking about how to keep innovating in ways that really boost user productivity, without causing too much disruption when a new feature might not be as popular or easy to use.

*Applying the approach and outcomes*

* The team decided to roll out new features gradually by using feature flags, so users get access to new features incrementally.
* During planning, they define who should see the feature first. Usually a small group of users gets early access. Based on how that group responds, the team expands the rollout to more users until everyone's on the new version. As more people start using the features, the support team tracks what comes up in support cases and shares those insights internally, and possibly in the external FAQ too.

## Check your knowledge

1.

Which fundamental principle is for safe deployment practices?

All deployments should be automated through pipelines.

All deployments should be performed manually.

Only deployments to production should be automated.

Only deployments to nonproduction environments should be automated.

2.

Which of the following is a recommended deployment strategy?

Prefer large, infrequent deployments.

Prefer small, frequent deployments.

Prefer large, frequent deployments.

Prefer small, infrequent deployments.

3.

How did Contoso adopt the approach of progressive exposure?

They created separate environments for each feature and exposed the environments to users when they were ready.

They had users enroll in a test program and exposed new features to the users in the program.

They used a blue-green deployment strategy to push a new version to a portion of the production environment, and then gradually increased the exposure of the new version.

They used feature flags to control the exposure of new features to users.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (5/6): Microsoft Azure Well-Architected Framework - Operational Excellence

### Unit (7/7): Summary

[Read in English](#)

# Summary

In this module, you learned about the six key principles of the Operational Excellence pillar in the Azure Well-Architected Framework.

The operational side of a workload matters just as much as the business side. When your processes run smoothly, it's easier to achieve your business goals while staying compliant, whether that's with internal policies or outside regulations. The real trick is making sure processes are consistent and repeatable every time.

**The goals of the Operational Excellence pillar are to do the right thing, to do it the right way, and to solve the right problems as a team.**

If you meet these goals, your workloads will keep running smoothly and predictably even when changes happen. But if you miss the mark on operational requirements, you could end up with failed deployments, a clunky user experience, and extra costs that could have been avoided with better planning and smoother implementation.

## Learn more

To learn more about the Well-Architected Framework and Azure services that improve operational excellence, see the following resources:

* [Operational Excellence design principles](/en-us/azure/well-architected/operational-excellence/principles)
* [Design review checklist for Operational Excellence](/en-us/azure/well-architected/operational-excellence/checklist)
* [Operational Excellence trade-offs](/en-us/azure/well-architected/operational-excellence/tradeoffs)
* [Cloud design patterns that support operational excellence](/en-us/azure/well-architected/operational-excellence/design-patterns)

---


## Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency

> **Context**: Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency

### Unit (1/6): Introduction

[Read in English](#)

# Introduction

The Performance Efficiency pillar in the Azure Well-Architected Framework helps ensure that your workload accomplishes its purpose within acceptable timeframes.

Performance efficiency is the ability of your workload to adjust to changes in demand. A workload must be able to handle an increase in load without compromising user experience. And when there's a decrease in load, the workload must conserve its resources. Capacity, or how much CPU and memory you have available, plays a major role in performance.

You don't want your workload design to just depend on preconfigured capacity. That approach might work fine up to a point, but after you go over that limit, the workload might slow down or even crash. And if you're under the capacity limit, you're burning through resources that you don't need, which means extra costs.

To keep your workload running smoothly over time, you need a good strategy that helps you stay on top of your performance goals. Don't treat performance like something you'll deal with later if problems come up in production. Instead, consider performance right from the start of the design process.

The concepts described in this module aren't all-inclusive of performance efficiency in a workload, but they represent the core principles and some of their key approaches. For a complete overview of the Well-Architected Framework pillars, check out the [Well-Architected Framework](/en-us/azure/well-architected) as you start planning and designing your architecture.

Each unit in this module dives into one [design principle](/en-us/azure/well-architected/cost-optimization/principles) and three approaches for that principle. You can find examples of the approaches in each unit to see how they can be applied to real-world scenarios. The examples are all based on fictional companies.

---

> **Context**: Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency

### Unit (2/6): Negotiate realistic performance targets

[Read in English](#)

# Negotiate realistic performance targets

| Have a clear idea of the user experience that you're aiming for. Create a benchmark and measure progress against the business requirements that you set. |
| --- |

From a performance angle, it's best to kick off your design process with clear performance targets. To set those up, you'll need a solid understanding of what the business needs and the level of service that the workload is expected to deliver. Work with the business stakeholders to define those expectations together. Instead of just focusing on technical metrics, think about what kind of impact is acceptable on the user experience, especially for the most important flows.

There's a bit of a loop here. You can't measure what you haven't defined, and you can't define much without some measurement. That's why it's important to keep tracking how the workload performs until everyone agrees on what counts as an acceptable threshold.

Performance and reliability targets go hand in hand. They both help shape the quality of service when it comes to performance, availability, and resilience. Without a clear definition, it's tough to measure, set up alerts, or run tests for performance. After you define your targets and figure out the actual numbers through testing over time, you can start automating tests to keep checking against those targets.

Stick to best practices when you're defining targets at a high level, even if they're just rough estimates or ranges to start with.

**Example scenario**

Contoso Bicycle is a direct-to-consumer bike brand based in the United States. Their development team started work on a new app to support their upcoming mobile bike repair service. Right now, the app is in the proof of concept (POC) stage. Technicians will use a mobile app to handle their schedules, manage work orders, and take payments. On the customer side, there will be a website where people can book service appointments. The web app, mobile app, and back-end API will likely be hosted on Azure App Service.

## Prepare to negotiate performance targets

**To get ready for negotiation, it helps to really understand the technical details, explore what's possible with the infrastructure that you have, and lean on results from any hands-on testing that you've done. Use historical data to give you a clearer picture of usage patterns and where the bottlenecks are. It's also smart to bring in outside perspectives, such as insights from market research, advice from experts, or guidance based on industry standards.**

You can make smart decisions by leaning on insights that come from real-world experience.

Performance targets focus on the user experience, and they're shaped by what's realistic, what's considered best practice in the industry, and what's trending in the market right now.

*Contoso's challenge*

* When the team has talked about the app with business stakeholders, performance hasn't really come up yet.
* The development team is new to Azure, so they're not too familiar with how performance and scaling work on the platform.
* Without clear direction from stakeholders or hands-on experience with what Azure can do, the team is a bit nervous that they'll have to deploy infrastructure for testing and then end up rebuilding it later.
* They're also concerned that when everyone meets next, no one will be ready to have a real conversation about what realistic performance targets should look like.

*Applying the approach and outcomes*

* The Contoso Bicycle business analysts and developers talked through their concerns and came up with a plan. The business analysts would dig into performance expectations by doing some competitive research and informal polling, while the development team would look into what Azure can do and explore the different pricing tiers.
* When the teams got back together with the business stakeholders, they brought all the data they gathered and used it as the starting point for a real conversation about performance targets. After talking through what kind of performance they could expect and what the costs might look like, everyone walked away feeling confident that App Service was the right fit for the workload.

## Negotiate performance targets effectively

**Work with the business owners to get a clear picture of what's being promised to users, especially when it comes to quality and any regulatory requirements that might apply. Keep your view broad for now. This isn't the time to get into the details. Be upfront about what counts as acceptable performance, based on the investment being made. Make sure you understand the bigger business picture and where growth is expected.**

Taking this approach helps you steer clear of assumptions that might not line up with what the business actually needs. It also brings more clarity and energy to the workload team.

When you understand the business context, including both functional and nonfunctional requirements, you might find opportunities to tweak the design in other areas of the Azure Well-Architected Framework. That kind of insight helps you make smarter trade-offs.

Defining those parameters early on can save you from the cost and hassle of having to redesign the solution later. It also makes sure your performance targets aren't just about today. They're set up to support where the workload is headed in the future, so your current work stays aligned with long-term goals.

*Contoso's challenge*

* The architecture team has a general sense of what might be acceptable, but they don't have any specifics yet. They feel pretty confident that their choice of application platform will help them avoid rework, but they'd feel a lot better if they had more concrete details to go on.
* So far, performance conversations have been pretty vague, such as "The website needs to be fast." That insight isn't super helpful when it comes to making design decisions.
* Without more clarity, the architects worry that they might end up over-engineering the solution just to be safe, or run into delays that could push back the production release.

*Applying the approach and outcomes*

* The business partners and the technical team got together to agree on some general but realistic performance targets, along with a few hard limits that absolutely need to be avoided. With that clarity, the architects can move forward with POCs as part of their early design work. That gives them a chance to validate their choice of application platform and share some early findings around performance and pricing.
* One big takeaway from the meeting was learning that Contoso Bicycle plans to operate only in the southwest United States during the first year, with plans to expand nationwide in year two. That kind of detail is super helpful and will definitely be factored into the design.

## Design with a flow-centric focus

**Map out the different flows in your workload, and figure out which ones matter most. Highlight those flows in your architecture diagram. For each flow, define a performance range from what you'd ideally want to what would be totally unacceptable. Take a close look at where each flow starts and ends. Think about how critical that path is, how often it's used, and how complex it is from an architectural standpoint.**

When you prioritize workload flows, you're making sure that your time and resources go toward the areas that really affect the user experience and business results.

Breaking the system down into its parts and understanding how they depend on each other helps you see what each component does and how it affects performance. It also gives you a heads-up on where problems might happen.

This kind of analysis helps you set a good performance baseline and gives you a clear starting point for making improvements.

*Contoso's challenge*

* So far, the technical team has worked with stakeholders to agree on some high-level performance targets, but they haven't focused on specific flows yet. For the design team to dig into flows like the service locator and payment flows, they'll need to know what's expected for each one.
* Without those details, there's a risk that the design could miss the mark, either by not giving enough resources to the flows that really matter or by overbuilding for flows that aren't as critical.

*Applying the approach and outcomes*

* After going over the user flows with the business team, the architecture team now has clear, detailed targets written down for each one. They've broken down the workload in a way that reflects the full range of performance expectations for each flow, from an aspirational range to an unacceptable range.
* The architects are aiming for those aspirational targets in their design so the system has room to grow and support new features later on. At the same time, they're being mindful of cost and other nonfunctional requirements, so they're making some trade-offs where it makes sense.
* With those targets locked in, the design is now complete. It's up to the implementation team to stick to those limits and speak up if they run into anything that makes the targets hard to reach with the current design.

## Check your knowledge

1.

Why did Contoso's technical team need to research performance capabilities in Azure?

The team wanted to verify that the pre-negotiated performance targets were realistic.

They needed to deploy a POC to test the performance of the platform.

The team was ready to deploy the workload to production.

The team needed to prepare for performance target negotiations.

2.

Which aspect should you cover in a performance target negotiation?

The performance targets for each Azure resource to be deployed

The anticipated growth pattern of the workload

The tolerable amount of downtime for the workload

The operations headcount required to support the workload

3.

True or false: Performance targets should be contextualized in terms of workload flows, not individual resources.

True

False

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency

### Unit (3/6): Design to meet capacity requirements

[Read in English](#)

# Design to meet capacity requirements

| Ensure that there's enough supply to keep up with what you expect people will need. |
| --- |

It's a good idea to stay ahead by keeping an eye on performance early. You should measure a baseline and have a rough idea of which parts of the system might cause trouble. You don't need to run a full performance test or dive into detailed optimization to do this. Taking these early steps helps set you up for good performance management from the start of the development lifecycle.

Try to look at the system as a whole instead of focusing on individual parts. Now isn't the time for fine-tuning. Getting too detailed with performance tweaks this early can lead to trade-offs in other areas. As you move further along, like when you begin user acceptance testing or get closer to production, you'll be able to identify which areas really need that extra optimization.

**Example scenario**

Contoso Manufacturing built a Java Spring-based microservices app that helps them keep an eye on and fine-tune their manufacturing processes. Right now, the development and operations team is working on moving the app from their on-premises setup over to Azure.

The Azure-hosted app will be built on Azure Spring Apps, Azure Database for MySQL, and Azure IoT Hub. Contoso has an Azure ExpressRoute connection to Azure.

## Design the workload effectively

**Choose the right resources across your technology stack so you can reach your performance goals and make sure everything works well together. Look for features that can handle your scalability needs, and try to strike a good balance between how much you're allocating and what the system actually needs. These considerations help you handle unexpected surges efficiently.**

When you analyze what each resource can do, you ensure that every part of the system is pulling its weight and helping with overall performance. It also helps you find any built-in scaling features to take advantage of.

Rightsizing your resources means that you can handle changes in demand without over-provisioning, which leads to cost savings.

*Contoso's challenge*

* Right now, Contoso is fully managing the on-premises app environment, and it's putting a lot of pressure on the team. They're handling everything from setting up and maintaining servers, networks, and storage to configuring and updating the Java Spring service runtime and all its dependencies.
* The team is looking forward to migrating to a PaaS model by using Azure Spring Apps, which will allow the team to focus more of their energy on making sure their application delivers the intended business value and less time on managing the infrastructure.
* This application plays a big role in Contoso's business and has strict performance requirements. So, as part of the migration, the team needs to be sure that the technology choices they make will support those requirements.

*Applying the approach and outcomes*

* After the team compares the different plans, they opt for the Azure Spring Apps Standard plan, which provides a fully managed service for Spring Boot apps and is optimized for production traffic. With support for up to 500 instances per application, the Standard plan gives them plenty of compute capacity to cover their highest expected usage.
* The service can be set up to scale out when demand goes up and scale back in when that extra compute capacity isn't needed.
* The team looked at the Enterprise plan too, since it can scale up to 1,000 instances per application. But they decided that kind of capacity isn't necessary right now. They also feel confident that they don't need the level of support or the extra features that come with the Enterprise plan at this stage.

## Forecast capacity needs properly

**To build a stronger performance model, plan your capacity based on both the demand that you expect and what your chosen resources can actually handle. Use predictive modeling to get ahead of any changes, whether they're expected or unexpected. And make sure you have clear performance targets that you can translate into technical requirements that the team can work with.**

Taking this approach helps you use your resources more efficiently and meet demand without over-provisioning, which means you avoid spending more than you need to. It also gives you a better view of how your design decisions affect performance.

*Contoso's challenge*

* To get the most out of their production machinery, Contoso Manufacturing runs the production line on a rotating schedule. They can make different products at different times throughout the day and keep everything running efficiently.
* Each product on the line needs different operations, which means the control application has to handle different levels of compute demand. When the production line switches from one product to another, the control application has to take on several extra tasks that require increased compute capacity, like analyzing data from the last run and updating the control algorithms for the machines.

*Applying the approach and outcomes*

* To handle the higher demand during changeovers, the team starts by pinpointing the flows that manage that part of the process. They document what kind of performance those flows need and estimate how much traffic they'll get by using data from the on-premises version of the application. With that information in hand, they move on to estimating how much compute capacity the microservices in those flows will need.
* Autoscaling is set up for these components so that extra resources are ready to go before the switch period starts, and then scaled back after those tasks are done.
* The team plans to fine-tune the autoscaling settings before rolling the application out to production, based on how it actually performs in the new environment.

## Proof of concept deployment

**Implement a proof of concept (POC) that validates your technical requirements and design choices.**

A POC is a great way to check if your design can actually meet the performance targets, and whether those targets make sense in the first place. Based on the load that you expect, you can see if the planned capacity is enough to meet those goals. You can also verify how your design choices affect cost.

*Contoso's challenge*

* While the application is still in development, the team is running extensive load and performance tests by using device simulators. They're using what they learn from those tests to fine-tune the autoscaling setup.
* One thing that might affect how well autoscaling works is the potential network latency between the Azure Spring Apps environment and the IoT devices on the manufacturing floor. Those devices connect to Azure through ExpressRoute. The team suspects that latency could be higher in Azure compared to the on-premises setup. They also think latency might vary depending on the time of day or where the devices are located.
* If latency goes up, it'll probably affect how many transactions each microservice instance can handle.

*Applying the approach and outcomes*

* To test their assumptions and gather metrics to fine-tune the setup, the team decides to roll out a POC in Azure. They build a test Azure Spring Apps environment that communicates with IoT devices spread across the manufacturing floor. These devices are connected to the on-premises network and registered with IoT Hub. Throughout the day, the test app randomly pings the devices and logs how long it takes to get a response.
* The data collected during this POC, along with the results from the load testing, will give the team a much clearer picture of how much compute capacity they'll actually need for the initial production launch.
* Based on the learnings from the POC, the team is also working on ways to improve their load test cases by making them better reflect real-world response times.

## Check your knowledge

1.

In the context of designing to meet capacity requirements, what is one way that you can choose the right resources for your workload?

Look at the pricing of the resources and choose the cheapest option.

Look for services that are in public preview, and prefer those services over services that are generally available.

Consider features that can fulfill the scalability requirements of your workload.

Choose the most expensive option for your workload's components to ensure that you have enough capacity.

2.

What should you use predictive modeling for?

To forecast the future capacity requirements of your workload

To observe the current performance of the workload

To predict the likelihood of a failure in your workload

To predict the likelihood of a security breach in your workload

3.

What is one hypothesis that Contoso was trying to validate with their POC deployment?

That the Azure platform could support their application design

That they could use Azure Kubernetes Service (AKS) to host their application

That they could successfully migrate their data to Azure

That latency communicating with their on-premises IOT devices might affect their compute requirements

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency

### Unit (4/6): Achieve and sustain performance

[Read in English](#)

# Achieve and sustain performance

| Put safeguards in place to keep performance from slipping while the system is running and as it grows or changes over time. |
| --- |

Development isn't a one-time effort. It's an ongoing process. Expect changes in performance as features change. User patterns and profiles can change, and even optimizations made in other areas of the Azure Well-Architected Framework can have an impact. Any of these changes can put extra pressure on your workload resources, so it's important to monitor how everything performs as the system grows and changes.

Safeguard the system from changes so that it doesn't slide back on performance targets. Build testing and monitoring right into the development process. Run performance tests in production by using real load, and simulate that load with automated testing before you go live. In both cases, have monitoring in place so you can verify how everything holds up and catch any problems early.

As you move through the development life cycle, run different types of tests at each stage. Early on, check the proof of concept (POC) to make sure the performance results aren't totally unexpected. As development moves forward, do some quick, manual tests to set performance benchmarks. In the build phase, start putting together automated performance tests that check latency, stress levels, load capacity, and any other traits outlined in the test plans.

Monitoring needs to be part of the whole process, not just something you do on the side. It helps you see how the system and its resources are performing over time. That way, you can make adjustments to get the most out of them and keep everything running up to performance standards.

Keep in mind that performance targets can shift over time as things change. Make sure to update the performance model based on the metrics you've tested and monitored. Be clear about whether those changes boosted performance, slowed it down, or didn't make a difference at all in how the flows are running.

Always be open to resetting expectations and having new conversations with business stakeholders when needed.

**Example scenario**

Contoso Event Solutions has a product that entrance staff can use to scan tickets on a mobile device and quickly let authorized guests into a venue. The system works in both a fully offline mode and a cloud-connected version, which is great for venues that are worried about ticket duplication. The offline mode runs really well, but the online version had been falling short of its performance goals.

The development team spent a couple of cycles improving it, and now it's meeting those targets. Business stakeholders are now looking to grow the customer base and start supporting larger venues soon.

## Test for performance in development

**Make performance tests part of your quality gates so they can either approve or deny a release from moving forward to production.**

These checkpoints ensure that each step in the deployment process meets the right performance standards before moving on. They help catch any unexpected drops in performance early. For example, if performance takes a big hit, you might hold off on releasing until it's back on track.

*Contoso's challenge*

* The team has put a lot of time and effort into getting the online version of the application to perform well, but right now, there's nothing in place to stop performance from regressing again.
* The next feature they plan to add will let venues choose to show a photo of the attendee along with the ticket scan for extra verification. There's a chance that pulling up and downloading the photo could slow things down a bit.
* Without a clear process in place, there's a real risk that adding new features could hurt the performance of both the online and offline versions, and they might end up missing their targets.

*Applying the approach and outcomes*

* The team has added automated performance tests to the build pipeline. By setting up strict "go or no-go" rules based on performance, they feel more confident that new features won't get released if they cause a performance regression.
* It was a smart move for the team to set up that testing because it caught a bug in the latest build. The bug made the app try to connect to the internet to download an image, even when the scanner was in offline mode, which caused a timeout every time someone scanned a ticket. Thanks to the automated tests, the team found the problem early and fixed it before the new version went out.

## Optimize through observability

**Set up a process that you can reuse to monitor real transactions in production and see when performance starts drifting from your targets. Also, run synthetic transactions in production and set up alerts to catch any performance slowdowns.**

You want a clear view of how your system actually performs when it handles real-world traffic, which is something that tests alone can't fully capture. Then you can get ahead of problems and spot areas to improve, like possible bottlenecks, resources that aren't being used effectively, and other concerns that might slow things down.

*Contoso's challenge*

* During an event where they're using online ticket validation, the back-end system is heavily used.
* There's an application performance monitoring (APM) system in place, but it hasn't been used to monitor the health of production transactions.

*Applying the approach and outcomes*

* The team decided to update their processes so they can track health metrics more effectively:
  + They set up alerts based on performance percentiles and outliers. If no alerts come up, it means that the system is handling most ticket scans within the expected range.
  + After an offline event is complete, the ticket scan telemetry is uploaded in batches. That data also goes through a check to look for any performance problems.
  + The team added synthetic transaction testing to boost their performance monitoring. Since most events happen on weekends and in the evenings, they run synthetic transaction tests during the week to build a more stable performance baseline.

## Handle workload changes intelligently

**Address performance erosion as usage grows, features change, and data builds up over time so things keep running smoothly. If fine-tuning only gives you short-term benefits, it might be time to reset expectations and set new performance targets.**

By taking this approach, you can keep performance steady before it starts slipping in ways that hurt the user experience beyond what's acceptable.

Changing targets resets the performance model, and you don't waste time optimizing a system that has already reached its capacity.

*Contoso's challenge*

* The sales team has been aggressively onboarding new event venues into the system. Business is good.
* The workload monitoring system started to notice a steady dip in the performance budget over time, even though no new features have been added.
* If nothing changes, this trend could lead to a serious drop in performance. It could get bad enough that the workload might not hold up if something goes wrong.

*Applying the approach and outcomes*

* The team notices that as more customers come on board, the data lookup for online events is doing some heavy scanning across the dataset for a lot of queries.
* Some query tuning has helped keep the growing usage from making things worse. Looking ahead, the team plans to split different events into separate data partitions. This approach should cut down on how much scanning the queries have to do and help the workload keep scaling smoothly.
* They also realize that there's room to scale better by clearing out ticketing data from older events. Since the ticket validation system doesn't need to search through past events, that data can be moved to a separate store just for reporting and historical lookups.

## Check your knowledge

1.

True or false: Performance testing during production isn't recommended.

True

False

2.

Which aspects of your workload should you monitor to help ensure that you meet performance targets?

Both real and synthetic transactions

Only synthetic transactions

Only real transactions

Neither real or synthetic transactions

3.

Why is the Contoso team planning on changing their database structure?

To fix broken images in the application

To improve security

To handle increased load

To begin the process of migrating to a new database solution

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency

### Unit (5/6): Improve efficiency through optimization

[Read in English](#)

# Improve efficiency through optimization

| Improve system efficiency within your defined performance targets to get more value out of your workload. |
| --- |

The targets set during the initial phase are based on a reasonable level of user experience, given various constraints. It's worth revisiting and adjusting those targets to make the experience even better. To do that, you need a clear picture of how the system's being used, how it's changed, and how the platform or technology has evolved. The cycle of monitoring, optimizing, testing, and deploying is an ongoing process.

When you optimize for efficiency, the workload can run by using fewer resources. That might leave you with extra capacity, which opens up a few options. You can use the capacity to make the system more reliable, reduce it to save on costs, or support new product features without needing more infrastructure.

When the system starts running more efficiently, it's a great time to set new performance targets and make sure you're keeping up with them.

**Example scenario**

Contoso's HR engineering team handles custom integrations to the company's HR information system. These integrations include finance for payroll, hiring data for government labor law reports, and a few others. Most of these integrations run as Azure functions written in C#, which are hosted on an Azure Arc-enabled Kubernetes cluster in the company's datacenter. Overall, the jobs run smoothly, but a few cause some stress for the team because delays in processing sometimes mean that the HR director doesn't get important data on time.

## Prioritize performance optimizations

**Set aside focused time to improve performance by tackling nonfunctional requirements and making improvements in functional areas. The main focus areas for this work include resource usage, code quality, data retention, and database queries.**

By going with this approach, you help create a culture that really values performance-focused improvements. It also keeps the team responsible for staying on top of performance trends and making sure the application keeps getting better.

*Contoso's challenge*

* The team is pretty scrappy, and their backlog is packed. Most of the time, they take a quick turnaround approach when building and launching integrations. They write the code, deploy it, and then jump straight into the next task.
* The team has been pulled into critical incident support often because senior leadership can't always get the data they need on time.
* Everyone on the team knows changes are needed, but they haven't made it a priority yet.

*Applying the approach and outcomes*

* The team now sets aside 20% of every sprint to tackle technical debt and focus on other performance improvements. That's giving them the space to focus on critical areas and make progress where it'll really count.
* By taking this approach the team is able to dedicate the time they need to fix the performance problems that have been slowing down data processing.

## Look for design improvements

**Improve the architecture by bringing in new design patterns and components that can boost performance, especially in ways that you didn't consider before because of tight timelines or budget limits.**

New design patterns and components can help fine-tune the system, which leads to a smoother user experience and saves money over time. For example, adding caching or bringing in a content delivery network can make a noticeable difference.

*Contoso's challenge*

* The team has used Azure Functions and trigger-based flows for several years, and they haven't taken time to look into other options.

*Applying the approach and outcomes*

* The team starts exploring other ways to use Azure Functions and finds that durable functions support a fan-out model, which can help them run a specific payroll task in parallel.
* The team adds this pattern to their design catalog for future use. It's also a good reminder that improving performance isn't just about cleaning up code or data. Sometimes it's about rethinking the approach altogether.

## Analyze telemetry and trends

**Use monitoring tools to dig into historical trends and find which flows and code paths could really use a performance boost. Tools like application performance monitoring (APM) and profilers are great for this task. They help you find operation hot paths and other spots in the system that might be slowing things down.**

After you find the areas that keep causing trouble, the team can focus their energy where it'll make the biggest difference.

*Contoso's challenge*

* The team has instrumented all functions with Application Insights.
* They mostly use Application Insights for break-fix problems and for the logging sink.
* Historically, they've relied on feedback from senior leadership to figure out where to focus improvement efforts.

*Applying the approach and outcomes*

* While the feedback is important, the team notices that Application Insights actually does a pretty good job of finding hotspots in the apps that it watches.
* The team starts making use of this feature, and since they already know which flows matter most, it's becoming a really useful part of their 20% time focused on technical improvements and efficiency.
* Using Application Insights, the team was able to proactively identify a risky integration and handled it before a leadership team member ran into a problem.

## Check your knowledge

1.

How did the Contoso team change their development process to address ongoing performance problems?

They removed their team from internal messaging groups.

They dedicated time during each cycle to address performance problems.

They added more developers to the team.

They stopped development of new functions.

2.

Which strategy helps improve the efficiency of your workload?

Implementing new design patterns and components

Relaxing the security requirements of your workload

Adding more developers to your team

Using services in public preview

3.

What type of tool can help you analyze performance trends and identify execution bottlenecks?

A security information and event management tool

A log management tool

An application performance monitoring tool

A network performance monitoring tool

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (6/6): Microsoft Azure Well-Architected Framework - Performance Efficiency

### Unit (6/6): Summary

[Read in English](#)

# Summary

In this module, you learned about the five key principles of the Performance Efficiency pillar in the Azure Well-Architected Framework.

Performance efficiency is about using your workload resources in a smart way. Without a good strategy, itâs tough to stay ahead of user needs. A strong approach focuses on keeping performance steady over time and adapting to changes without hurting the user experience. The ideas in this module can help you build a strategy that supports ongoing improvement and sets you up for long-term success.

## Learn more

To learn more about the Well-Architected Framework and Azure services that improve performance, see the following resources:

* [Performance Efficiency design principles](/en-us/azure/well-architected/performance-efficiency/principles)
* [Design review checklist for Performance Efficiency](/en-us/azure/well-architected/performance-efficiency/checklist)
* [Performance Efficiency trade-offs](/en-us/azure/well-architected/performance-efficiency/tradeoffs)
* [Cloud design patterns that support performance efficiency](/en-us/azure/well-architected/performance-efficiency/design-patterns)

---

