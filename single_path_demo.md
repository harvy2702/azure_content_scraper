# Learning Path: AZ-305: Design identity, governance, and monitor solutions

Source: https://learn.microsoft.com/en-us/training/paths/design-identity-governance-monitor-solutions/

## Table of Contents

- [Module (1/3): Design governance](#module-13-design-governance)
  - [Unit (1/11): Introduction](#unit-111-introduction)
  - [Unit (2/11): Design for governance](#unit-211-design-for-governance)
  - [Unit (3/11): Design for management groups](#unit-311-design-for-management-groups)
  - [Unit (4/11): Design for subscriptions](#unit-411-design-for-subscriptions)
  - [Unit (5/11): Design for resource groups](#unit-511-design-for-resource-groups)
  - [Unit (6/11): Design for resource tags](#unit-611-design-for-resource-tags)
  - [Unit (7/11): Design for Azure Policy](#unit-711-design-for-azure-policy)
  - [Unit (8/11): Design for role-based access control (RBAC)](#unit-811-design-for-role-based-access-control-rbac)
  - [Unit (9/11): Design for Azure landing zones](#unit-911-design-for-azure-landing-zones)
  - [Unit (10/11): Module assessment](#unit-1011-module-assessment)
  - [Unit (11/11): Summary and resources](#unit-1111-summary-and-resources)
- [Module (2/3): Design authentication and authorization solutions](#module-23-design-authentication-and-authorization-solutions)
  - [Unit (1/13): Introduction](#unit-113-introduction)
  - [Unit (2/13): Design for identity and access management (IAM)](#unit-213-design-for-identity-and-access-management-iam)
  - [Unit (3/13): Design for Microsoft Entra ID](#unit-313-design-for-microsoft-entra-id)
  - [Unit (4/13): Design for Microsoft Entra business-to-business (B2B)](#unit-413-design-for-microsoft-entra-business-to-business-b2b)
  - [Unit (5/13): Design for Azure Active Directory B2C (business-to-customer)](#unit-513-design-for-azure-active-directory-b2c-business-to-customer)
  - [Unit (6/13): Design for conditional access](#unit-613-design-for-conditional-access)
  - [Unit (7/13): Design for identity protection](#unit-713-design-for-identity-protection)
  - [Unit (8/13): Design for access reviews](#unit-813-design-for-access-reviews)
  - [Unit (9/13): Design service principals for applications](#unit-913-design-service-principals-for-applications)
  - [Unit (10/13): Design managed identities](#unit-1013-design-managed-identities)
  - [Unit (11/13): Design for Azure Key Vault](#unit-1113-design-for-azure-key-vault)
  - [Unit (12/13): Module assessment](#unit-1213-module-assessment)
  - [Unit (13/13): Summary and resources](#unit-1313-summary-and-resources)
- [Module (3/3): Design a solution to log and monitor Azure resources](#module-33-design-a-solution-to-log-and-monitor-azure-resources)
  - [Unit (1/7): Introduction](#unit-17-introduction)
  - [Unit (2/7): Design for Azure Monitor data sources](#unit-27-design-for-azure-monitor-data-sources)
  - [Unit (3/7): Design for Azure Monitor Logs (Log Analytics) workspaces](#unit-37-design-for-azure-monitor-logs-log-analytics-workspaces)
  - [Unit (4/7): Design for Azure Workbooks and Azure insights](#unit-47-design-for-azure-workbooks-and-azure-insights)
  - [Unit (5/7): Design for Azure Data Explorer](#unit-57-design-for-azure-data-explorer)
  - [Unit (6/7): Module assessment](#unit-67-module-assessment)
  - [Unit (7/7): Summary and resources](#unit-77-summary-and-resources)

---


## Module (1/3): Design governance

> **Context**: Module (1/3): Design governance

### Unit (1/11): Introduction

[Read in English](#)

# Introduction

The term governance describes the general process of establishing rules and policies. Governance ensures those rules and policies are enforced.

A good governance strategy helps you maintain control over the applications and resources that you manage in the cloud. Maintaining control over your environment ensures that you stay compliant with:

* Industry standards, such as information security management.
* Corporate or organizational standards, such as ensuring that network data is encrypted.

Governance is most beneficial when you have:

* Multiple engineering teams working in Azure.
* Multiple subscriptions to manage.
* Regulatory requirements that must be enforced.
* Standards that must be followed for all cloud resources.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/tailwind-traders-logo.png)

Tailwind Traders is a fictitious home improvement retailer. The company operates retail hardware stores across the globe and online. As you work through this lesson, suppose you're the CTO for Tailwind Traders. You're aware of the opportunities offered by Azure and also understand the need for strong governance. Without strong governance, the company might end up with an environment that's difficult to manage, and costs that are hard to track and control. You're interested in understanding how Azure manages and enforces governance standards.

### Learning objectives

In this module, you learn how to:

* Design for governance.
* Design for management groups.
* Design for Azure subscriptions.
* Design for resource groups.
* Design for Azure Policy.
* Design for resource tags.
* Design for Azure landing zones.

### Skills measured

The content in this module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design identity, governance, and monitoring solutions

* Design a governance solution

  + Recommend a structure for management groups, subscriptions, and resource groups, and a strategy for resource tagging.
  + Recommend a solution for managing compliance.

### Prerequisites

* Conceptual knowledge of governance policies, resource organization, and subscription management.
* Working experience with organizing resources, applying governance policies, and enforcing compliance requirements.

---

> **Context**: Module (1/3): Design governance

### Unit (2/11): Design for governance

[Read in English](#)

# Design for governance

[Governance](/en-us/azure/cloud-adoption-framework/govern/guides/) provides mechanisms and processes to maintain control over your applications and resources in Azure. Governance involves determining your requirements, planning your initiatives, and setting strategic priorities.

To effectively apply your governance strategies, you must first create a hierarchical structure for your organizational environment. This structure lets you apply governance strategies exactly where they're needed. The governance strategies we cover in this module are Azure policy and resource tags.

![Diagram of the Azure hierarchy that shows the tenant root group, management groups, subscriptions, resource groups, and resources.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/governance-strategies.png)

A typical Azure hierarchy has four levels: management groups, subscriptions, resource groups, and resources. We examine the details of these levels later in this module.

* **Management groups** help you manage access, policy, and compliance for multiple subscriptions.
* **Subscriptions** are logical containers that serve as units of management and scale. Subscriptions are also billing boundaries.
* **Resource groups** are logical containers into which Azure resources are deployed and managed.
* **Resources** are instances of services that you create. For example, virtual machines, storage, and SQL databases.

Note

The **tenant root group** contains all the management groups and subscriptions. This group allows global policies and Azure role assignments to be applied at the directory level.

---

> **Context**: Module (1/3): Design governance

### Unit (3/11): Design for management groups

[Read in English](#)

# Design for management groups

[Management groups](/en-us/azure/governance/management-groups/overview) are containers that help you manage access, policy, and compliance across **multiple subscriptions**.â You can use management groups to:

* Limit the regions where virtual machines can be created, across subscriptions.
* Provide user access to multiple subscriptions by creating one role assignment inherited by other subscriptions.
* Monitor and audit role and policy assignments, across subscriptions.

### Things to know about management groups

As you plan the governance strategy for Tailwind Traders, consider these characteristics of management groups:

* Management groups can be used to aggregate policy and initiative assignments via Azure Policy.
* A management group tree can support up to [six levels of depth](/en-us/azure/governance/management-groups/overview). This limit doesn't include the tenant root level or the subscription level.
* Azure role-based access control authorization for management group operations isn't enabled by default.
* By default, all new subscriptions are placed under the root management group.

### Things to consider when creating management groups

Tailwind Traders has Sales, Corporate, and Information Technology (IT) departments. The Sales department manages offices in the West and in the East. The Corporate main office includes Human Resources (HR) and Legal. The IT department handles research, development, and production. There are currently two applications hosted in Azure.

Here's a proposed management group hierarchy for your organization:

![Diagram of management groups for the sales, corporate, and IT departments.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/management-groups.png)

* **Design management groups with governance in mind**. Use Azure policies at the management group level for all workloads that require the same security, compliance, connectivity, and feature settings.
* **Keep the management group hierarchy reasonably flat**. Plan the Tailwind Traders hierarchy to have no more than three or four levels of management groups. A flat hierarchy has less flexibility and complexity for large organizations. A hierarchy with too many levels can be difficult to manage.
* **Consider a top-level management group**. Implement a top-level management group to support common platform policy and Azure role assignments across the entire organization. A Tailwind Traders management group can be a top-level management group for all organizational-wide policies.
* **Consider an organizational or departmental structure**. Design your management groups based on your organization's structure. Separate the management groups for each Tailwind Traders department like Sales, Corporate, and IT.
* **Consider a geographical structure**. Build your management groups by using a geographical structure to allow for compliance policies in different regions. Allocate unique management groups for governance in the West and East sales regions for Tailwind Traders.
* **Consider a production management group**. Institute a production management group to create policies that apply to all corporate products. A production management group for Tailwind Traders can provide product-specific policies for corporate applications.
* **Consider a sandbox management group**. Offer a sandbox management group for users to experiment with Azure. The sandbox provides isolation from your development, test, and production environments. Users can experiment with resources that might not yet be allowed in official Tailwind Traders production environments.
* **Consider isolating sensitive information in a separate management group**. Secure sensitive data by using a corporate management group for Tailwind Traders. The separate management group provides both standard and enhanced compliance policies for the main office.

---

> **Context**: Module (1/3): Design governance

### Unit (4/11): Design for subscriptions

[Read in English](#)

# Design for subscriptions

Azure Subscriptions are logical containers that serve as units of management and scale and billing boundaries. Limits and quotas can be applied, and each organization can use subscriptions to manage costs and resources by group.â

### Things to know about subscriptions

To use Azure, you must have an Azure subscription. A subscription provides you with a logical container to create and pay for Azure products and services. There are [several types of subscriptions](https://azure.microsoft.com/support/legal/offer-details/), such as Enterprise Agreement and Pay-As-You-Go.

![Diagram of Microsoft Entra ID showing the subscription types - dev, test, and production.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/azure-active-directory-subscriptions.png)

As you plan the governance strategy for Tailwind Traders, consider these characteristics of subscriptions:

* Subscriptions can provide separate billing environments, such as development, test, and production.
* Policies for individual subscriptions can help satisfy different compliance standards.
* You can organize specialized workloads to scale beyond the limits of an existing subscription.
* By using subscriptions, you can manage and track costs for your organizational structure.

### Things to consider when creating subscriptions

You defined your strategy for the Tailwind Traders management group structure. Now you need to determine where to assign subscriptions. Here's one possible solution:

![Diagram that shows subscription options for Tailwind Traders departments, such as sales, corporate, and IT.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/subscriptions-example.png)

* **Treat subscriptions as a democratized unit of management**. Align your subscriptions to meet specific Tailwind Traders business needs and priorities.
* **Group subscriptions together under management groups**. Group together subscriptions that have the same set of policies and Azure role assignments to inherit these settings from the same management group. For Tailwind Traders, both the West and East subscriptions can inherit policy settings from the Sales management group.
* **Consider a dedicated shared services subscription**. Use a shared services subscription to ensure all common network resources are billed together and isolated from other workloads. Examples of shared services subscriptions include Azure ExpressRoute and Virtual WAN.
* **Consider subscription scale limits**. Subscriptions serve as a scale unit for component workloads. Large, specialized workloads like high-performance computing, IoT, and SAP are all better suited to use separate subscriptions. By having separate subscriptions for different Tailwind Traders groups or tasks, you can avoid [resource limits](/en-us/azure/azure-resource-manager/management/azure-subscription-service-limits) (such as a limit of 50 Azure Data Factory integrations).
* **Consider administrative management**. Subscriptions provide a management boundary, which allows for a clear separation of concerns. Does Tailwind Traders require separate administrators for each subscription? The Corporate management group could have a single subscription for both the HR and Legal departments.
* **Consider how to assign Azure policies**. Both management groups and subscriptions serve as a boundary for the assignment of Azure policies. Workloads like those for the Payment Card Industry (PCI) typically require extra policies to achieve compliance. Rather than using a management group to group workloads that require PCI compliance, you can achieve the same isolation with a subscription. These types of decisions ensure you don't have too many Tailwind Traders management groups with only a few subscriptions.
* **Consider network topologies**. Virtual networks can't be shared across subscriptions. Resources can connect across subscriptions with different technologies, such as virtual network peering or Virtual Private Networks (VPNs). Consider which Tailwind Traders workloads must communicate with each other when you decide if a new subscription is required.
* **Consider making subscription owners aware of their roles and responsibilities**. Conduct a quarterly or biannual access review by using Microsoft Entra Privileged Identity Management. Access reviews ensure privileges don't proliferate as users move within the Tailwind Traders customer organization.

Note

When it comes to subscriptions, one size doesn't fit all. A solution that works for one business unit might not be suitable for another. Explore your options.

---

> **Context**: Module (1/3): Design governance

### Unit (5/11): Design for resource groups

[Read in English](#)

# Design for resource groups

[Resource groups](/en-us/azure/azure-resource-manager/management/overview) are logical containers into which Azure resources are deployed and managed.â These resources can include web apps, databases, and storage accounts. You can use resource groups to:

* Place resources of similar usage, type, or location in logical groups.
* Organize resources by life cycle so all the resources can be created or deleted at the same time.
* Apply role permissions to a group of resources or give a group access to administer a group of resources.
* Use resource locks to protect individual resources from deletion or change.

### Things to know about resource groups

As you plan the governance strategy for Tailwind Traders, consider these characteristics of resource groups:

* Resource groups have their own location (region) assigned. This region is where the metadata is stored.
* If the resource group's region is temporarily unavailable, you can't update resources in the resource group because the metadata is unavailable. The resources in other regions still function as expected, but you can't update them.
* Resources in the resource group can be in different regions.
* A resource can connect to resources in other resource groups. You can have a web application that connects to a database in a different resource group.
* Resources can be [moved between resource groups](/en-us/azure/azure-resource-manager/management/move-resource-group-and-subscription) with some exceptions.
* You can add a resource to or remove a resource from a resource group at any time.
* Resource groups can't be nested.
* Each resource must be in one, and only one, resource group.
* Resource groups can't be renamed.

### Things to consider when creating resource groups

Tailwind Traders has two Azure-based applications (App1 and App2). Each application has a web service with SQL database, virtual machines, and storage. You need to decide how to organize the resource groups for Tailwind Traders.

![Diagram that shows the resource groups for the production applications.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/resource-groups.png)

* **Consider group by type**. Group resources by type for on-demand services that aren't associated with an app. For Tailwind Traders, you can have a resource group for the SQL databases (SQL-RG) and a separate resource group (WEB-RG) for the web services.

  ![Diagram that shows separate resource groups for the database and web applications.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/group-type.png)
* **Consider group by app**. Group resources by app when all resources have the same policies and life cycle. This method can also be applied to test or prototype environments. For Tailwind Traders, App1 and App2 can have separate resource groups. Each group can have all the resources for the specific application.

  ![Diagram that shows separate resource groups for App1 and App2.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/group-app.png)
* **Consider group by department, group by location (region), and group by billing (cost center)**. Review other grouping strategies that aren't common but might be useful in your situation.
* **Consider a combination of organizational strategies**. Don't restrict your Tailwind Traders strategy to using only a single resource group option. A combination of options is best.
* **Consider resource life cycle**. Design your resource groups according to life cycle requirements. Do you want to deploy, update, and delete certain resources at the same time? If so, place these resources in the same resource group.
* **Consider administration overhead**. Include overhead planning in your strategy. How many resource groups would you like to manage? Does Tailwind Traders use centralized or decentralized Azure administrators?
* **Consider resource access control**. Implement access control for your resource groups. At the resource group level, you can assign Azure policies, Azure roles, and resource locks. [Resource locks](/en-us/azure/azure-resource-manager/management/lock-resources?tabs=json) prevent unexpected changes to critical resources.
* **Consider compliance requirements**. Plan to build in support for compliance in your Tailwind Traders strategy. Do you need to ensure your resource group metadata is stored in a particular region?

---

> **Context**: Module (1/3): Design governance

### Unit (6/11): Design for resource tags

[Read in English](#)

# Design for resource tags

[Resource tags](/en-us/azure/azure-resource-manager/management/tag-resources?tabs=json) are another way to organize resources. Tags provide extra information, or metadata, about your resources.

Tip

Before you start a resource tagging project, ask yourself what you want to accomplish. Can you use the tags to enable more effective searching for Tailwind Traders? Do automated scripts use tags? Be sure to clearly define your goals.

### Things to know about resource tags

As you plan the governance strategy for Tailwind Traders, consider these characteristics of resource tags:

* A resource tag consists of a name-value pair. For example, `env = production` or `env = dev, test`.
* You can assign one or more tags to each Azure resource, resource group, or subscription.
* Resource tags can be added, modified, and deleted. These actions can be done with PowerShell, the Azure CLI, Azure Resource Manager (ARM) templates, the REST API, or the Azure portal.
* [Tags can be applied](/en-us/azure/azure-resource-manager/management/tag-resources) to a resource group. However, tags applied to a resource group aren't inherited.

### Things to consider when creating resource tags

You created the organizational hierarchy for Tailwind Traders. Now you need to determine which resource tags to apply.

![Diagram that shows an example hierarchy of resource tags.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/resource-tags.png)

* **Consider your organization's taxonomy**. Align your resource tags with accepted department nomenclature. Are there recognized terms for compliance or cost reporting for the Tailwind Traders organization? Add tags for office locations, confidentiality levels, or other defined policies.
* **Consider whether you need IT-aligned or business-aligned tagging**. Implement IT-aligned tagging or business-aligned tagging, or a combination of these approaches to be most effective.

  Tip

  Many organizations are shifting from IT-aligned to business-aligned tagging strategies.

  The following table describes the tagging options in detail.

  | Alignment | Description | Example scenarios |
  | --- | --- | --- |
  | **IT-aligned** | The IT-aligned option is useful for tracking workload, application, function, or environment criteria. This option can reduce the complexity of monitoring assets. IT-aligned tagging simplifies making management decisions based on operational requirements. | Tailwind Traders printers are busy 80% of the time. We have five high-speed color printers and should buy more. Use IT-aligned tagging to support printer resource workload and function. |
  | **Business-aligned** | The Business-aligned option helps to focus on accounting, business ownership, cost responsibility, and business criticality. This option provides improved accounting for costs and value of IT assets to the overall business. You can use Business-aligned tagging to shift the focus from an asset's operational cost to an asset's business value. | The Tailwind Traders Marketing department's promotional literature increased sales revenue 10%. We should invest in more printing capabilities. Use Business-aligned tagging to support marketing resource ownership, accounting, and cost. |
* **Consider the type of tagging required**. Plan to use different types of resource tags to support the Tailwind Traders organization. Resource tags generally fall into five categories: functional, classification, accounting, partnership, and purpose.

  | Tag type | Description | Example name-value pairs |
  | --- | --- | --- |
  | **Functional** | Functional tags categorize resources according to their purpose within a workload. This tag shows the deployed environment for a resource, or other functionality and operational details. | - `app = catalogsearch1`   - `tier = web`   - `webserver = apache`   - `env = production, dev, staging` |
  | **Classification** | Classification tags identify resource usage. | - `confidentiality = private`   - `SLA = 24hours` |
  | **Accounting** | Accounting tags allow a resource to be associated with specific groups within an organization for billing purposes. | - `department = finance`   - `program = business-initiative`   - `region = northamerica` |
  | **Partnership** | Partnership tags provide information about the people (other than IT members) who are associated with a resource, or otherwise affected by the resource. | - `owner = jsmith`   - `contactalias = catsearchowners`   - `stakeholders = user1;user2;user3` |
  | **Purpose** | Purpose tags align resources to business functions to better support investment decisions. | - `businessprocess = support`   - `businessimpact = moderate`   - `revenueimpact = high` |
* **Consider starting with a few tags and then scale out**. The resource tagging approach you choose can be simple or complex. Rather than identify all the possible tags required by the Tailwind Traders organization, prototype with just a few important or critical tags. Determine how effective the tagging scheme is before you add more resource tags.
* **Consider using Azure policy to apply tags and enforce tagging rules and conventions**. Resource tagging is only effective if used consistently across an organization. You can use Azure policy to require that certain tags be added to new resources as they're created. You can also define rules that reapply tags when deleted.
* **Consider which resources require tagging**. Keep in mind that you don't need to enforce that a specific tag is present on all Tailwind Traders resources. You might decide that only mission-critical resources have the `Impact` tag. All nontagged resources would then not be considered as mission critical.

Note

To implement an effective resource tagging structure, be sure to seek input from the different stakeholders in your organization.

---

> **Context**: Module (1/3): Design governance

### Unit (7/11): Design for Azure Policy

[Read in English](#)

# Design for Azure Policy

[Azure Policy](https://azure.microsoft.com/services/azure-policy) is a service in Azure that enables you to create, assign, and manage policies to control or audit your resources. These policies enforce different rules over your resource configurations so the configurations stay compliant with corporate standards.

### Things to know about Azure Policy

As you plan the governance strategy for Tailwind Traders, consider these characteristics of Azure Policy:

* Azure Policy lets you define both individual policies and groups of related policies, called *initiatives*. Azure Policy comes with many [built-in policy](/en-us/azure/governance/policy/samples/built-in-policies) and [initiative](/en-us/azure/governance/policy/samples/built-in-initiatives) definitions.
* Azure policies are inherited down the hierarchy.
* You can scope and enforce Azure policies at different levels in the organizational hierarchy.
* Azure Policy evaluates all resources in Azure and Arc-enabled resources (specific resource types that are hosted outside of Azure).
* Azure Policy highlights resources that aren't compliant with the current policies.
* Use Azure Policy to prevent noncompliant resources from being created, and automatically remediate noncompliant resources.
* Azure Policy integrates with Azure Pipelines by applying predeployment and post-deployment policies.

### Things to consider when using Azure Policy

You're ready to consider how to apply Azure Policy settings to your Tailwind Traders applications. You apply some policies at the Production management group level. Other policies can be assigned at the application level.

![Diagram that shows different Azure policies applied at the Production and Application resource group levels.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/azure-policy-choices.png)

* **Consider using the Azure Policy compliance dashboard**. Use the Azure Policy compliance dashboard to analyze the overall state of the environment. The dashboard offers an aggregated view where you can drill down to see Tailwind Traders policies for each resource and level. The tool provides bulk remediation for existing resources and automatic remediation for new resources, to resolve issues rapidly and effectively.
* **Consider when Azure Policy evaluates resources**. Plan for how Azure Policy evaluates your Tailwind Traders resources at specific times. Understand when and how evaluations are triggered. There might be a delay in identifying noncompliant resources. The following events or times trigger an evaluation:

  + A resource is created, deleted, or updated in scope with a policy assignment.
  + A policy or an initiative is newly assigned to a scope.
  + An assigned policy or initiative for a scope is updated.
  + The standard compliance evaluation cycle (occurs once every 24 hours).
* **Consider how to handle a noncompliant resource**. Determine how you're going to handle noncompliant resources for Tailwind Traders. An organization can have a different way of handling noncompliance depending on the resource. Here are some examples:

  + Deny changes to the resource.
  + Log changes to the resource.
  + Alter the resource before or after the change.
  + Deploy related compliant resources.
* **Consider when to automatically remediate noncompliant resources**. Decide if you want Azure Policy to do automatic remediation for noncompliant resources. Remediation is especially useful in resource tagging. Azure Policy can tag resources and reapply tags that are removed. You can use Azure Policy to ensure all resources in a certain resource group are tagged with a specific tag like `Location` to identify the region.
* **Consider how Azure Policy is different from role-based access control (RBAC)**. It's important to understand that Azure Policy and Azure RBAC are different. For your Tailwind Traders strategy, Azure RBAC and Azure Policy should be used together to achieve full scope control.

  + You use Azure Policy to ensure the resource state is compliant with the organization's business rules. Compliance doesn't depend on who made the change or who has permission to make changes. Azure Policy evaluates the state of a resource, and acts to ensure the resource stays compliant.
  + You implement Azure RBAC to focus on user actions at different scopes. Azure RBAC manages who can access Azure resources, what they can do with those resources, and what areas they can access. If actions need to be controlled, use Azure RBAC. If a user has access to complete an action, but the result is a noncompliant resource, Azure Policy still blocks the action.

### Control resource access

After you determine your identity management solution for Tailwind Traders, it's time to think about resource access. What resources should these identities be able to access? How do you enforce that access? How do you monitor and review the access?

A user's identity goes through several phases. Initially, the user has no access. Access can be granted through RBAC and verified with Microsoft Entra Conditional Access. Microsoft Entra ID Protection can be used to monitor the user's access. Periodically, Microsoft Entra access reviews confirm the access is still required.

---

> **Context**: Module (1/3): Design governance

### Unit (8/11): Design for role-based access control (RBAC)

[Read in English](#)

# Design for role-based access control (RBAC)

[Azure RBAC](/en-us/azure/role-based-access-control/overview) allows you to grant access to Azure resources that you control. Azure RBAC evaluates each request for access and determines if access should be blocked, not allowed, or allowed.

RBAC is an allow model. An *allow model* means when a user is assigned a specific role, Azure RBAC allows the user to perform the actions associated with that role. A role assignment could grant a user read permissions to a resource group. To have write permissions, the role would need to explicitly allow write access.

### Things to know about Azure RBAC

Suppose you need to manage access to resources in Azure for Tailwind Traders Development, Engineering, and Marketing teams. Here are some scenarios you can implement with Azure RBAC:

* Allow one user to manage virtual machines in a subscription, and allow another user to manage virtual networks.
* Allow members of a database administrator group to manage SQL databases in a subscription.
* Allow a user to manage all resources in a resource group, such as virtual machines, websites, and subnets.
* Allow an application to access all resources in a resource group.

### Things to consider when using Azure RBAC

You have a plan for how to apply Azure Policy settings to your Tailwind Traders applications. Now consider how to integrate Azure RBAC to control user privileges and resource access.

* **Consider the highest scope level for each requirement**. Your first step is to accurately define each role definition and its permissions. Next, assign the roles to specific users, groups, and service principles. Lastly, scope the roles to management groups, subscriptions, resource groups, and resources. Assign each role at the highest scope level that meets the requirements.

  ![Diagram that shows how a role definition is assigned to a resource and then scoped.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/role-definition-assignment-scope.png)
* **Consider the access needs for each user**. As you plan your access control strategy, it's a best practice to grant users the least privilege they need to get their work done. This method makes it easier to separate team member responsibilities. By limiting roles and scopes, you limit what resources are at risk if a security principle is ever compromised. You can create a diagram like the following example to help plan your Azure RBAC roles for Tailwind Traders.

  ![Diagram that shows how to plan roles of different scope levels within the organization.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/scope-role-matrix.png)
* **Consider assigning roles to groups, and not users**. To make role assignments more manageable, avoid assigning roles directly to users. Instead, assign roles to groups. Assigning roles to groups helps minimize the number of role assignments.
* **Consider when to use Azure policies**. [Azure policies](/en-us/azure/governance/policy/overview) are used to focus on resource properties. During deployment, an Azure policy can be used to ensure users can deploy only certain virtual machines in a resource group. By using a combination of Azure policies and Azure RBAC, you can provide effective access control in your Tailwind Traders solution. The following table compares these access models.

  |  | Azure Policy | Azure RBAC |
  | --- | --- | --- |
  | **Description** | Defined policies to ensure resources are compliant with a set of rules. | Authorization system that provides fine-grained access controls. |
  | **Main focus** | Focused on the properties of resources. | Focused on what resources users can access. |
  | **Implementation** | Specify a set of rules. | Assign roles and scopes. |
  | **Default access** | By default, policy rules are set to *allow*. | By default, all access for all users is *denied*. |
* **Consider when to create a custom role**. Sometimes, the built-in roles don't grant the precise level of access you need. [Custom roles](/en-us/azure/role-based-access-control/custom-roles) allow you to define roles that meet the specific needs of your organization. Custom roles can be shared between subscriptions that trust the same Microsoft Entra ID.
* **Consider how to resolve overlapping role assignments**. Azure RBAC is an additive model, so your effective permissions are the sum of your role assignments. Consider a user is granted the **Contributor** role at the subscription scope and the **Reader** role on a resource group. The sum of the Contributor permissions and the Reader permissions is effectively the Contributor role for the subscription. Therefore, in this case, the Reader role assignment has no impact.

---

> **Context**: Module (1/3): Design governance

### Unit (9/11): Design for Azure landing zones

[Read in English](#)

# Design for Azure landing zones

An [Azure landing zone](/en-us/azure/cloud-adoption-framework/ready/landing-zone/) provides an infrastructure environment for hosting your workloads. Landing zones ensure key foundational principles are put in place before you deploy services.

To use an analogy, shared city utilities like water, gas, and electricity are available to new homes before they're built. In the same manner, the network, identity and access management, policies, and monitoring configuration for landing zones must be ready before you try to deploy. These "utilities" for landing zones need to be active and ready to help streamline the application migration process.

### Things to know about Azure landing zones

As you plan the governance strategy for Tailwind Traders, consider these characteristics of Azure landing zones:

* Landing zones are management groups and subscriptions that are designed to scale according to business needs and priorities.

  The following diagram shows landing zones for SAP, Corporate, and Online applications.

  ![Diagram of a management group and subscription organization that uses landing zones.](https://learn.microsoft.com/en-us/training/wwl-azure/design-governance/media/landing-zones.png)
* Azure policies are associated with landing zones to ensure continued compliance with the organization platform.
* Landing zones are pre-provisioned through code.
* A landing zone can be scoped to support application migrations and development to scale across the organization's full IT portfolio.
* The Azure landing zone accelerator can be deployed into the same Microsoft Entra tenant for an existing Azure architecture. The accelerator is an Azure-portal-based deployment.

### Things to consider when using Azure landing zones

You're ready to finalize your governance strategy for Tailwind Traders. Consider how you can use Azure landing zones to scale your design:

* **Consider including landing zones in your design**. Include landing zones in your overall Azure infrastructure design. You can use subscriptions as a unit of management and scale aligned with business needs and priorities. Apply Azure Policy to provide guardrails and ensure continued compliance with your organization's platform, along with the applications that are deployed onto it.
* **Consider creating landing zones through code**. Implement landing zones that are pre-provisioned through code. As your situation changes, you should expect to refactor the code. Use an iterative approach that maximizes learning opportunities and minimizes time to business success. You can minimize refactoring by having a central IT team to review both short term and long-term scenarios.
* **Consider using the [Azure landing zone accelerator](/en-us/azure/cloud-adoption-framework/ready/landing-zone/#azure-landing-zone-accelerator)**. Use the accelerator to provide a full implementation of the conceptual architecture, along with opinionated configurations for key components like management groups and policies.
* **Consider focusing on your applications**. Focus on application-centric migrations and development rather than pure infrastructure lift-and-shift migrations, such as moving virtual machines.
* **Consider Azure-native design and aligning with the platform**. Favor using Azure-native platform services and capabilities, when possible. It's crucial to align with the Azure platform roadmap to ensure that new capabilities are made available within customer environments.
* **Consider scoping for both migrations and green field situations**. Scope the landing zone to support application migrations and green field development at scale in Azure. This expansion allows for a design that can scale across your organization's complete IT portfolio, which looks well beyond a short-term cloud-adoption plan.
* **Consider [transitioning existing architectures to Azure landing zones](/en-us/azure/cloud-adoption-framework/ready/enterprise-scale/transition)**. Take advantage of landing zones for existing Azure architecture. Deploy the Azure landing zone accelerator into the same Microsoft Entra tenant in parallel with the current environment. You can create a new management group structure that doesn't affect the existing environment.

Note

It's recommended to conduct an [Azure landing zone review](/en-us/assessments/?mode=pre-assessment&id=21765fea-dfe6-4bc4-8bb7-db9df5a6f6c0), to host workloads that you plan to build in or migrate to the cloud. This assessment is designed for customers with two or more years of experience. If you're new to Azure, this assessment helps you identify investment areas for your adoption strategy.

Congratulations! You have all the information you need to design and implement a strong governance strategy.

---

> **Context**: Module (1/3): Design governance

### Unit (10/11): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders is planning on making some significant changes to their governance solution. They would like your assistance with recommendations and questions. Here are the specific requirements:

* **Consistency across subscriptions**. It appears each subscription has different policies for the creation of virtual machines. The IT department would like to standardize the policies across the Azure subscriptions.
* **Ensure critical storage is highly available**. There are several critical applications that use storage. The IT department wants to ensure the storage is made highly available across regions.
* **Identify research and development costs**. The CFO wants to know the cost estimates for a new project. The costs are spread out across multiple departments.
* **ISO compliance**. Tailwind Traders wants to certify that it complies with the ISO 27001 standard. The standard requires resource groups, policy assignments, and templates.

### Answer the following questions

Choose the best response for each of the questions.

1.

How can Tailwind Traders ensure policies are implemented across multiple subscriptions?

Add a resource tag that includes the required policy.

Create a management group and place all the relevant subscriptions in the new management group.

Add a resource group and place all the relevant subscriptions in it.

2.

How can Tailwind Traders ensure applications use geo-redundancy to create highly available storage applications?

Add a resource tag to each storage account for geo-redundant storage.

Add a geo-redundant resource group to contain all the storage accounts.

Add an Azure policy that requires geo-redundant storage.

3.

How can Tailwind Traders report all the costs associated with a new product?

Add a resource tag to identify which resources are used for the new product.

Add a resource group and move all product assets into the group.

Add a spreadsheet and require each department to log their costs.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (1/3): Design governance

### Unit (11/11): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to design with governance in mind. You discovered different strategies for implementing an organizational hierarchy, and enforcing rules and policies. You reviewed options for designing governance that uses management groups, resource groups, and resource tagging with Azure Policy settings on Azure subscriptions. You explored the advantages to deploying with Azure landing zones.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open an **Edge browser** and choose **Copilot** (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* How can I use Azure management groups, subscriptions, and resource groups to design a governance structure for a large enterprise customer?
* Should I use a flat or hierarchical management group structure for a small regional company? Why?
* What is the purpose of Azure resource tagging? Provide an example of when and why I would use resource tagging.
* Compare and contrast Azure RBAC with Azure Policy including usage cases, pros, and cons. Are there other Azure compliance features I should know about?
* What is the Well Architected Framework? Provide an example explaining how the framework can be applied to an Azure governance solution.

## Learn more with Azure documentation

* Read about [governance in the Microsoft Cloud Adoption Framework for Azure](/en-us/azure/cloud-adoption-framework/govern).
* Organize resources with [management groups in Azure Governance](/en-us/azure/governance/management-groups/overview).
* Organize and manage [Azure subscriptions with Microsoft Cloud Adoption Framework](/en-us/azure/cloud-adoption-framework/ready/azure-best-practices/organize-subscriptions).
* Plan [how to name resources and tags with Microsoft Cloud Adoption Framework](/en-us/azure/cloud-adoption-framework/decision-guides/resource-tagging/?toc=/azure/azure-resource-manager/management/toc.json).
* Review [recommended policies for Azure services from Azure Policy](/en-us/azure/governance/policy/concepts/recommended-policies).

## Learn more with self-paced training

* Build a [cloud governance strategy on Azure](/en-us/learn/modules/build-cloud-governance-strategy-azure).
* Describe [core Azure architectural components](/en-us/learn/modules/azure-architecture-fundamentals).
* Explore [Microsoft Cloud Adoption Framework for Azure](/en-us/learn/modules/microsoft-cloud-adoption-framework-for-azure).
* Secure your [Azure resources with Azure RBAC](/en-us/learn/modules/secure-azure-resources-with-rbac).
* Learn about [enterprise-scale landing zones in the Microsoft Cloud Adoption Framework for Azure](/en-us/learn/modules/enterprise-scale-introduction).
* Choose the best [Azure landing zone to support your requirements for cloud operations](/en-us/learn/modules/cloud-adoption-framework-ready).

## Learn more with optional practical exercises

* Learn how to configure [list access by using Azure RBAC and the Azure portal](/en-us/learn/modules/secure-azure-resources-with-rbac/4-list-access?source=learn).

---


## Module (2/3): Design authentication and authorization solutions

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (1/13): Introduction

[Read in English](#)

# Introduction

Authentication technologies are used to control who can access a system. When a process or user tries to access a system, the authentication scheme identifies if the requesting process or user is known. When a user or process is allowed access, they're referred to as *authenticated*. Authentication helps to protect unwanted access to a system by allowing access only to users or processes that are authenticated.

Authorization mechanisms provide a more granular level of access control by guarding access to specific resources. When an authenticated process or user tries to access a particular resource, the authorization scheme verifies if the user or process has permission to access the requested resource. Authorization also considers the type of access requested, such as read-only, write, or administrate.

Authentication and authorization work together to help you manage your corporate identities, and ensure strong protection for your organization. With these technologies, you can:

* Control access to your organization and corporate resources.
* Store corporate passwords and secrets in a secure manner.
* Integrate your identity solution for users and applications into Microsoft Entra ID.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. The company operates retail hardware stores across the globe and online.

As you work through this module, suppose you're the CTO for Tailwind Traders. You're aware of the opportunities offered by Azure and understand the importance of authentication and authorization. Without strong identity mechanisms, the company might experience a data access breach or compromised information security. You're interested in understanding how Azure can help you manage and enforce your corporate identities.

You ask the question, "What is the Tailwind Traders identity solution?" At first, this question might seem too simple. But managing and protecting your corporate identities requires planning and careful design.

In this module, we answer these questions:

* What identity providers does Azure offer?
* What identity protections are available?

## Learning objectives

In this module, you learn how to:

* Design for identity and access management.
* Design for Microsoft Entra ID.
* Design for Microsoft Entra business-to-business (Microsoft Entra B2B).
* Design for Azure Active Directory B2C (business-to-customer).
* Design for conditional access.
* Design for identity protection.
* Design for access reviews.
* Design for managed identities.
* Design for service principals for applications.
* Design for Azure Key Vault.

## Skills measured

The content in the module helps you prepare for Exam AZ-305: Designing Microsoft Azure infrastructure solutions. The module concepts are covered in:

Design authentication and authorization solutions

* Recommend an authentication solution.
* Recommend an identity management solution.
* Recommend a solution for authorizing access to Azure resources.
* Recommend a solution for authorizing access to on-premises resources.
* Recommend a solution to manage secrets, certificates, and keys.

## Prerequisites

* Conceptual knowledge of identity assignment solutions, role-based access control (RBAC), and identity protection methods.
* Working experience creating, assigning, and securing corporate identities.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (2/13): Design for identity and access management (IAM)

[Read in English](#)

# Design for identity and access management (IAM)

To implement authentication and authorization, Azure Architects design identity and access management (IAM) solutions. These solutions must work for all users, applications, and devices. A strong IAM solution should have unified identity management, secure adaptive access, simplified identity governance, and a seamless user experience.

![Diagram of the four basic guidelines for a strong IAM solution.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/identity-access.png)

### Things to know about IAM

As you look at your authentication and authorization options for Tailwind Traders, consider these characteristics of a strong IAM solution:

* **Unified identity management**. Manage all your identities and access to all your applications in a central location, whether theyâre in the cloud or on-premises, to improve visibility and control.
* **Seamless user experience**. Provide an easy, fast sign-in experience to keep your users productive, reduce time spent managing passwords, and increase end-user productivity.
* **Secure adaptive access**. Protect access to resources and data by using strong authentication and risk-based adaptive access policies without compromising the user experience.
* **Simplified identity governance**. Control access to applications and data for all users and admins. Automated identity governance ensures only authorized users have access.

### Things to consider when using IAM

Your first step is to determine the ideal IAM solution for Tailwind Traders. The following table lists three basic choices. We'll look closely at these options in the next units.

* **Consider using Microsoft Entra ID**. Develop with [Microsoft Entra ID](https://azure.microsoft.com/services/active-directory/) for a solution that combines core directory services, application access management, and identity protection. Microsoft Entra ID provides an identity and access management system for Tailwind Traders employees that can operate in a cloud or hybrid environment.
* **Consider your business-to-business (B2B) requirements**. Support collaboration for guest users and external business partners of Tailwind Traders, such as suppliers and vendors. Build your solution with Microsoft Entra B2B (business-to-business) to support business-to-business operations.
* **Consider your business-to-customer scenarios**. Control how Tailwind Traders customers sign up, sign in, and manage their profiles when they use your apps. Use [Azure AD B2C (business-to-customer)](/en-us/azure/active-directory-b2c/overview) to develop a Microsoft Entra solution that supports customer-focused operations.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (3/13): Design for Microsoft Entra ID

[Read in English](#)

# Design for Microsoft Entra ID

[Microsoft Entra ID](/en-us/azure/active-directory/fundamentals/active-directory-whatis) is the Azure solution for identity and access management. Microsoft Entra ID is a multitenant, cloud-based directory, and identity management service. It combines core directory services, application access management, and identity protection into a single solution. Microsoft Entra ID can be used in cloud or hybrid environments.

![Diagram that shows how Microsoft Entra Connect syncs Active Directory Domain Services and Microsoft Entra ID.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/on-premises-identities.png)

### Things to know about Microsoft Entra identity management

As you plan the identity and access management strategy for Tailwind Traders, consider these characteristics of Microsoft Entra ID:

* You can implement Microsoft Entra ID as a **cloud-only identity solution** for all your Tailwind Traders employee user accounts.
* The cloud-only identity solution provides both identity management and protection for your accounts, including role-based access control (RBAC), conditional access, and access reviews. We examine these features later in this module.
* Microsoft Entra ID also offers a **hybrid identity solution** for identity management in Tailwind Traders hybrid environments.
* In hybrid environments, Microsoft Entra ID [extends on-premises Active Directory](/en-us/azure/active-directory/hybrid/whatis-hybrid-identity) to the cloud.
* With Microsoft Entra Connect or Microsoft Entra Connect cloud sync, you can bring on-premises identities into Microsoft Entra ID. After the on-premises accounts are in Microsoft Entra ID, they'll get the benefits of easy management and identity protection.

### Things to consider when using Microsoft Entra identity management

Tailwind Traders plans to use Microsoft Entra ID in its identity management solution. There are several considerations to review as you work on the configuration.

* **Consider benefits of centralized identity management**. (Microsoft recommended) Integrate your on-premises and cloud directories when you're working in a hybrid identity scenario. Integration enables your Tailwind Traders IT team to manage accounts from one location, whenever an account is created. Centralized integration also helps your users be more productive by providing a common identity for accessing both cloud and on-premises resources.
* **Consider using a single Microsoft Entra instance**. Use a single authoritative source and consistency to increase clarity and reduce security risks from human errors and configuration complexity. Designate a single Microsoft Entra directory as the authoritative source for Tailwind Traders corporate and organizational accounts.
* **Consider limiting account synchronization**. Don't synchronize accounts to Active Directory that have high privileges in your existing Microsoft Entra Tailwind Traders instance. By default, Microsoft Entra Connect filters out these high privileged accounts. This configuration mitigates the risk of adversaries pivoting from cloud to on-premises assets (which could result in a major incident).
* **Consider password hash synchronization**. Enable [password hash synchronization](/en-us/azure/active-directory/hybrid/whatis-phs) to sync user password hashes from on-premises to a cloud-based Microsoft Entra instance. This sync helps to protect Tailwind Traders against leaked credentials being replayed from previous sign-ins.
* **Consider single sign-on (SSO)**. Enable SSO to reduce the need for multiple passwords. Multiple passwords increase the likelihood of users reusing passwords or using weak passwords. With SSO, users provide their primary work or school account for their domain-joined devices and company resources. Their application access can be automatically provisioned (or deprovisioned) based on their Tailwind Traders organization group memberships and their status as an employee.
* **Consider overhead of managing separate identities**. Calculate the overhead of not integrating the Tailwind Traders on-premises identity with their cloud identity. Separate identities can result in extra account management. This overhead increases the likelihood of mistakes and security breaches.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (4/13): Design for Microsoft Entra business-to-business (B2B)

[Read in English](#)

# Design for Microsoft Entra business-to-business (B2B)

Every organization needs to work with external users. [Microsoft Entra business-to-business (B2B)](/en-us/azure/active-directory/external-identities/what-is-b2b) is a feature of Microsoft Entra ID that enables you to securely collaborate with external partners. Your partner users are invited as guest users. You remain in control of what they have access to, and for how long.

![Diagram that shows how business-to-business users are invited to Microsoft Entra ID.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/external-identities.png)

### Things to know about Microsoft Entra B2B

Let's explore how the Microsoft Entra B2B features can support external users in a business-to-business solution for Tailwind Traders.

* With Microsoft Entra B2B, the external partner uses their own identity management solution. Microsoft Entra ID isn't required.
* Tailwind Traders doesn't need to manage the *external* accounts or passwords.
* Tailwind Traders doesn't need to sync the external accounts or manage the account lifecycles.
* External users use their identities to collaborate with the Tailwind Traders organization. The identities are managed by the partner themselves, or by another external identity provider on their behalf.
* Guest users sign in to the Tailwind Traders apps and services with their own work, school, or social identities.
* Microsoft Entra B2B makes it possible for Tailwind Traders to collaborate with external partner users.

  ![Diagram that shows how guest users are invited to Microsoft Entra ID.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/business-to-business-guest-users.png)

  1. External users are invited as guest users to access the Tailwind Traders directory. You might fill in a form with the guest user's details and send them a custom invitation message.
  2. The guest user receives the Tailwind Traders invitation via email. The first time the invite link is used, the user is asked for consent. The user must accept the permissions needed by Microsoft Entra B2B before they can gain access to Tailwind Traders.
  3. If you enabled multifactor authentication (MFA), the user provides the extra details for their account. When MFA is configured, the user must enter a verification code sent to their mobile device before they're granted access.
  4. The guest user is then forwarded to the access panel page for Tailwind Traders. The page shows all the apps and services that you shared with that user. These apps and services can be cloud-based, or on-premises.

### Things to consider when using Microsoft Entra B2B

Tailwind Traders wants to provide identity management for partners, external vendors, and guest users. As the CTO, you'd like to use Microsoft Entra B2B to implement this support. Here are some options to keep in mind.

* **Consider designating an app owner to manage guest users**. (Microsoft recommended) Delegate guest user access to Tailwind Traders app owners because the owners know best who should be given access to their apps.
* **Consider conditional access policies to control access**. Define conditional access policies to intelligently grant or deny access to users. Conditional access policies use factors that aren't credential-based. You might make it mandatory for users to be on specific device platforms like Android or Windows. You might block users from accessing Tailwind Traders, if they don't meet the required location criteria.
* **Consider the benefits of using MFA**. Set conditional access policies to require an [MFA process](/en-us/azure/active-directory/authentication/concept-mfa-howitworks), before the user can access Tailwind Traders apps. This action ensures that all users who access an app must pass an extra authentication challenge before accessing the app.
* **Consider integration with identity providers**. Integrate with identity providers so external users can sign in by using an existing account. Microsoft Entra ID supports external identity providers like Facebook, Microsoft accounts, Google, or enterprise identity providers. You can set up federation for Tailwind Traders with identity providers so external users can use their existing social or enterprise account. External users won't have to create a new account just to access your Tailwind Traders apps.
* **Consider self-service sign-up user flow**. Create a self-service sign-up user flow for external users who want to access your Tailwind Traders apps. As part of the sign-up flow, you can provide options for different social or enterprise identity providers, and collect information about the user. You can also customize the onboarding experience for B2B guest users.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (5/13): Design for Azure Active Directory B2C (business-to-customer)

[Read in English](#)

# Design for Azure Active Directory B2C (business-to-customer)

[Azure AD B2C](/en-us/azure/active-directory-b2c/overview) is a type of Microsoft Entra tenant for managing customer identities and their access to your apps. Azure AD B2C requires a Microsoft Entra tenant, but this tenant *isn't* the same as the Microsoft Entra tenant for your organization.

* The **Microsoft Entra tenant** represents your organization.
* The **Azure AD B2C tenant** represents the identities for your customer apps.

After you set up your Azure AD B2C tenant, you must register your app. You use user flows to manage things like user sign-ins and sign-ups. Your Azure AD B2C tenant lets you create multiple types of user flows.

![Diagram that shows how business-to-customer users are registered in the Microsoft Entra tenant.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/application-registration.png)

### Things to know about Azure AD B2C

You review the B2B features of Microsoft Entra ID and consider how they might be implemented in an identity solution for Tailwind Traders. Let's look at the customer features offered by Azure AD B2C.

* Azure AD B2C provides secure authentication for your customers by using their preferred identity providers.
* You can capture sign in, preference, and conversion data for your customers.
* Azure AD B2C stores custom attributes about customers so you can use the information in your apps.
* You can use branded registration and custom UI sign-in experiences.
* The B2C option lets you separate the organization account from the customer account.

### Things to consider when using Azure AD B2C

Tailwind Traders wants to investigate how to implement identity management for users who are customer of their products. Review the following points about using the Azure AD B2C solution.

* **Consider reusable flows for user journeys**. A user journey is the path that you want people to take in your app to achieve their goal. A Tailwind Traders user might want to make a new account, update their profile, or frequently check for other users. Azure AD B2C comes with preconfigured policies called [user flows](/en-us/azure/active-directory-b2c/user-flow-overview). You can reuse the same user flows across different apps. Reusing user flows creates a consistent user journey across all apps.
* **Consider allowing users to sign in with their social identities**. Support identity providers to enable Tailwind Traders users to sign in with their existing social or enterprise accounts. There's a long [list of identity providers](/en-us/azure/active-directory-b2c/add-identity-provider) and more are being added. Social providers include Amazon, Microsoft Entra ID, Facebook, LinkedIn, X, and Microsoft accounts.
* **Consider a customizable user interface to support branding**. Customize the pages in your Tailwind Traders user flow. Write your own HTML and CSS or use built-in templates called [page layout templates](/en-us/azure/active-directory-b2c/customize-ui?pivots=b2c-user-flow).
* **Consider integration with external user stores**. Azure AD B2C provides a directory that can hold 100 custom attributes per user. However, integration with external systems is also an option. You can use Azure AD B2C for authentication, but delegate to an external customer relationship management (CRM) or customer loyalty database as the source of truth for customer data.
* **Consider third-party identity verification and proofing**. Use Azure AD B2C to facilitate identity verification and proofing for Tailwind Traders by collecting user data. Pass the data to a third-party system to perform validation, trust scoring, and approval for user account creation.

## Compare B2B to B2C identity solutions

Now that you have some basic knowledge about the Microsoft Entra identity solutions, let's compare the options for Tailwind Traders.

|  | Microsoft Entra B2B (business-to-business) | Azure AD B2C (business-to-customer) |
| --- | --- | --- |
| **Define your focus** | Tailwind Traders wants to collaborate with business partners from external organizations like suppliers, partners, and vendors. You support users as guest users in your directory, and they might or might not use IT. | Tailwind Traders wants to engage with customers of their products. You manage users in a separate Microsoft Entra directory / tenant. |
| **Identify your users** | Your users represent a Tailwind Traders partner company, or be employees of Tailwind Traders. | Your users are customers of Tailwind Traders who represent themselves. |
| **Manage user profiles** | Tailwind Traders manage partner user profiles through access reviews, email verification, or access and blocklists. | Customer users of Tailwind Traders manage their own profiles. |
| **Store user information** | You manage external users in the same directory as Tailwind Traders employees, but the external users are annotated as guest users. Guest users can be managed the same way as employees, added to the same groups, and so on. | You manage external users in the Azure AD B2C directory. They're managed separately from the Tailwind Traders employee and partner directory (if any). |
| **Enable user discovery and support privacy** | Partner users of Tailwind Traders are discoverable and they can find other users from their organization. | Customer users of Tailwind Traders are invisible to other users. Privacy and content are enforced. |
| **Work with identity providers** | External users collaborate by using work accounts, school accounts, any email address, SAML and WS-Fed based identity providers, Gmail, and Facebook. | Consumer users with local app accounts (any email address or user name), various supported social identities, and users with corporate and government-issued identities access the apps. |
| **Customize UI and support branding** | You expect to use customized UI branding for the host or inviting organization (Tailwind Traders). | You want the branding to be fully customizable per app or organization and not specific to Tailwind Traders. |

## WoodGrove Groceries tutorial

We prepared a tutorial to help you in the decision making process for choosing a Microsoft Entra identity solution. [WoodGrove Groceries](https://woodgrovedemo.com/?azure-portal=true) is a live web app created by Microsoft to demonstrate several Azure AD B2C features.

Important

After you complete the WoodGrove Groceries tutorial, take a moment to decide if Azure B2B or Azure B2C would be required by your own organization. Write down a few thoughts on how these options would be used.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (6/13): Design for conditional access

[Read in English](#)

# Design for conditional access

[Conditional Access](/en-us/azure/active-directory/conditional-access/overview) is a tool that Microsoft Entra ID uses to allow (or deny) access to resources. When a user signs in, Conditional Access examines who the user is, where the user is, and from what device the user is requesting access. Based on these signals, Conditional Access can allow access, enforce multifactor authentication (MFA), or deny access.

![Diagram that shows how the Conditional Access tool evaluates conditions and determines access.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/conditions-actions.png)

### Things to know about Conditional Access

As you plan the solution for Tailwind Traders, review these characteristics of Conditional Access.

* MFA supports granular control. You can use MFA selectively and require it for certain users only.
* Microsoft Entra ID allows named locations to be used with app policies to control access.
* Service access can be restricted through approved client apps only.
* Access to apps can be limited to [managed devices](/en-us/azure/active-directory/conditional-access/concept-condition-filters-for-devices) that meet your security and compliance standards.
* Untrusted sources can be blocked, such as sources from an unknown or unexpected location.
* [Report-only mode](/en-us/azure/active-directory/conditional-access/concept-conditional-access-report-only) helps admins evaluate the impact of Conditional Access policies before enabling them in their environment.
* The [What If](/en-us/azure/active-directory/conditional-access/what-if-tool) tool helps you plan and troubleshoot Conditional Access policies.

Note

To use Conditional Access, you need a Microsoft Entra ID P1 or P2 license. If you have a Microsoft 365 Business Premium license, you also have access to Conditional Access features.

### Things to consider when using Conditional Access

Tailwind Traders wants to implement Conditional Access into their identity solution. Review the following scenarios to determine the best options for your use of the Conditional Access tool.

* **Consider MFA for more granular control**. Implement selective MFA and provide a more granular experience for Tailwind Traders users. If a user is from a known location, you might not require extra authentication. For users from unknown or unexpected locations, you can challenge them to supply the second authentication factor.
* **Consider preventing access from specific geographic areas**. Exclude geographic areas that you don't expect Tailwind Traders to interact with. Use Microsoft Entra ID to create named locations for the geographic areas. Create a policy for all apps to block sign-in attempts from the named locations. Be sure to exempt your admins from this policy!
* **Consider access only from managed devices**. Tailwind Traders supports access to their cloud resources from a proliferation of devices, which helps user productivity. Protect the environment by restricting devices with an unknown protection level to access only certain resources. Require user access from only managed devices that meet Tailwind Traders standards for security and compliance.
* **Consider access only from approved client apps.** Protect Tailwind Traders corporate data by enabling access to services through approved client apps only. Employees use their mobile devices for both personal and work tasks. You must decide whether to manage the entire device or just the data on it. If you manage only the data and access, you can require access from only approved cloud apps.
* **Consider using policies to handle compromised accounts.** Enable one or more default policies to handle compromised accounts:

  + Require all users to register for MFA.
  + Require a password change for users who are high-risk.
  + Require MFA for users with medium or high sign-in risk.
* **Consider blocking access.** Block access to override all other assignments for a user. You can block your entire Tailwind Traders organization from signing on to your tenant. Blocking can be helpful when you're migrating an app to Microsoft Entra ID, but you aren't ready for anyone to sign-in yet. You can also block certain network locations from accessing your cloud apps, or block apps that use legacy authentication from accessing your tenant resources.
* **Consider blocking legacy authentication protocols**. Attackers exploit weaknesses in older protocols every day, particularly for password spray attacks. Configure Conditional Access to [block legacy protocols](/en-us/azure/active-directory/conditional-access/howto-conditional-access-policy-block-legacy) from accessing Tailwind Traders apps.
* **Consider running Report-only mode**. Run Report-only mode to predict the number and names of Tailwind Traders users who are affected with common deployment initiatives. Use Report-only mode to test blocking legacy authentication, requiring MFA, and implementing sign-in risk policies.
* **Consider using the What If tool**. Use the What If tool to test your proposed Conditional Access policies before you implement them.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (7/13): Design for identity protection

[Read in English](#)

# Design for identity protection

[Identity Protection](/en-us/azure/active-directory/identity-protection/overview-identity-protection) is a tool that allows organizations to accomplish three key tasks:

* [Automate the detection and remediation of identity-based risks](/en-us/azure/active-directory/identity-protection/howto-identity-protection-configure-risk-policies).
* [Investigate risks](/en-us/azure/active-directory/identity-protection/howto-identity-protection-investigate-risk) by using data in the Azure portal.
* [Export risk detection data](/en-us/azure/sentinel/connect-azure-ad-identity-protection) to other tools.

The signals that are generated and fed into Identity Protection can be exported to other tools. You learned how the Conditional Access tool can make decisions based on your organization's policies. By using Identity Protection, you can pass this information to a security information and event management (SIEM) tool for more investigation.

In the following workflow, the administrator first configures the risk policies that then monitor for identity risks. When a risk is detected, the policies enforce measures to remediate it. A policy might, for example, prompt a user to reset their password in response to a risk detected. The user then resets their password, and the risk is remediated.

![Diagram that shows automated remediation.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/user-risk-level-evaluation.png)

### Things to know about Identity Protection

As the CTO of Tailwind Traders, you'd like to know how Identity Protection can be included in your authentication strategy. Consider the following characteristics of this tool.

* Identity Protection provides **risk policy** detection that includes any identified suspicious actions related to user accounts in the directory.
* Two risk policies are evaluated: user risk and sign-in risk:

  ![Diagram that shows risky users, risky sign-ins, and risk detections.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/risk-detections.png)
* [**User risk**](/en-us/azure/active-directory/identity-protection/concept-identity-protection-risks) represents the probability that a given identity or account is compromised. An example is when a user's valid credentials are leaked. User risks are calculated offline by using Microsoft's internal and external threat intelligence sources. Here are some user risks that can be identified:

  + **Leaked credentials**: Microsoft checks for leaked credentials from the dark web, paste sites, or other sources. These leaked credentials are checked against Microsoft Entra users' current valid credentials for valid matches.
  + **Microsoft Entra threat intelligence**: This risk detection type indicates user activity that's unusual for the given user or is consistent with known attack patterns.
* [**Sign-in risk**](/en-us/azure/active-directory/identity-protection/concept-identity-protection-risks) represents the probability that a given sign-in (authentication request) isn't authorized by the identity owner. Sign-in risk can be calculated in real time or offline. Here are some sign-in risks that can be identified:

  + **Anonymous IP address**: A sign-in attempt from an anonymous IP address like a Tor browser or an anonymized VPN.
  + **Atypical travel**: Two sign-ins from the same user that originate from a geographically distant location. Given past behavior, at least one of the locations might also be atypical for the user.
  + **Malware-linked IP address**: An infected IP address sign-in known to actively communicate with a bot server.
  + **Password spray**: A password spray attack where a bad actor tries to defeat lockout and detection by attempting sign-in with different user names and the same password.

### Things to consider when using Identity Protection

Tailwind Traders decides to implement Identity Protection into their security solution. Review these options that can enhance your strategy.

* **Consider "High" threshold for user risk policy**. (Microsoft recommended) Set the risk policy level for your Tailwind Traders users to "High." A high setting can detect for leaked credentials and unusual activity for a user, and check for known attack patterns. By setting the policy threshold to "high," you can spread a wide net to prevent attacks that target user credentials.
* **Consider "Medium and above" threshold for sign-in risk policy**. (Microsoft recommended) Configure the risk policy level for sign-in attempts to Tailwind Traders apps to "Medium and above." This setting supports the Identity Protection self-remediation options. Self-remediation, like password changes and MFA, have less impact than blocking users.
* **Consider investigating risks in the Azure portal**. Investigate Tailwind Traders risk events in the Azure portal and identify any weak areas in your security implementation. Download the risk events in .CSV format and view the output in the Security section of Microsoft Entra ID. Use the Microsoft Graph API integrations to aggregate your data with other sources.
* **Consider exporting your risk detection data**. Export the risk detection data for Tailwind Traders by using the Microsoft Sentinel data connector for Identity Protection.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (8/13): Design for access reviews

[Read in English](#)

# Design for access reviews

An employee of a company might work in several different roles during their tenure. Each position they hold can require access to different resources or have varying levels of permissions requirements. When an employee is first hired, they need initial access to corporate resources and apps. For each position they hold, they can have specific access requirements and privileges. When the employee leaves the company, their access is removed.

![Diagram that shows identity management for an employee from their hire date, to access for specific roles, to their access removed when they leave the company.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/employee-access-lifecycle.png)

To ensure employees and users always have the correct access, you can perform an *access review*. An [Microsoft Entra access review](/en-us/azure/active-directory/governance/access-reviews-overview) is a planned review of the access needs, rights, and history of user access.

As the Tailwind Traders CTO, you need to determine how you're going to do access reviews for your employees. You ask yourself:

* As new employees join, how can we ensure they have the access they need to be productive?
* As employees switch teams or leave the company, how do we make sure their existing access is removed?

### Things to know to determine the purpose of the Microsoft Entra access review

While you consider how to use Microsoft Entra access reviews for Tailwind Traders, think about the following characteristics of an access review.

* Access reviews mitigate risk by protecting, monitoring, and auditing access to critical assets.
* You use access reviews to help ensure the correct users have the correct access to the correct resources.
* Confirm correct user access to apps integrated with Microsoft Entra ID for single sign-on, including SaaS apps and line-of-business apps.
* Verify group memberships that are synchronized to Microsoft Entra ID, or created in Microsoft Entra ID or Microsoft 365, including Microsoft Teams.
* Check access packages that group resources (groups, apps, and sites) into a single package to manage access.
* Access reviews can also be used for Microsoft Entra roles and Azure Resource roles as defined in Privileged Identity Management (PIM).

### Determine who conducts the access reviews

Access reviews are only as good as the person doing the reviewing. Selecting good reviewers is critical to your success. The creator of the access review decides who conducts the review. This setting can't be changed after the review is started. There are three types of reviewers:

* **Resource owners**: The business owners of a resource.
* **Delegates**: A group of individuals selected by the access reviews admin.
* **End user**: A user who self-attests to their need for continued access.

When you create an access review, admins can choose one or more reviewers. All reviewers can start and carry out a review, and choose to grant the user continued access to a resource or remove their access.

### Things to consider when creating an access review plan

Before you implement access reviews for Tailwind Traders, you should plan the types of reviews that are relevant to your organization. You need to make business decisions about what you want to review and the actions to take based on those reviews.

Review the following implementation scenario of an access review plan for Microsoft Dynamics resources.

| Access review component | Implementation |
| --- | --- |
| **What are the resources to review** | Microsoft Dynamics resources |
| **How often should the access review be done** | Once a month |
| **Who are the reviewers** | Dynamics business group program managers |
| **How will reviewers be notified** | 24 hours before the start of the review, send email to the alias `Dynamics-PMs@tailwind-traders.org`. Include an encouraging custom message to secure reviewer cooperation. |
| **How long should the review take to complete** | At most, 24 hours, which is 48 hours after the reviewers are first notified. |
| **Are there automatic actions for these resources** | Yes. Automatic actions include:  - Remove access for any user account that has no interactive sign-in within 90 days.  - Remove users from the security group `dynamics-access`.   - Perform access review actions for any user accounts that aren't reviewed within the specified time to complete. |
| **Are there manual actions available to the reviewers** | Yes. Reviewers can approve user account removals before the automated action is completed, as desired. |
| **How will affected users be notified** | Send email to internal (member) users who are removed, explain their removal, and how they can regain access. |

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (9/13): Design service principals for applications

[Read in English](#)

# Design service principals for applications

When a user or application requests access to a resource, the user or app uses a *security principal*. The security principal defines the access policy and permissions for the user (*user principal*) or app (*service principal*) in the Microsoft Entra tenant. The principal supports core features like authentication for a user and app during sign-in, or authorization during resource access.

The Tailwind Traders organization is interested in implementing service principals for its applications. As the CTO, you need to understand the two ways an app can be represented in Microsoft Entra ID: as an application object, or by a service principal.

* **Application objects**: Although there are exceptions, an app object can be considered *the definition for an app*. An app object allows the service to know how to issue tokens to the app based on the object settings. The app object exists only in its home directory, even if it's a multitenant app that supports service principals in other directories.
* **Service principals**: The service principal for an app can be considered *an instance of an app*. Service principals generally reference an app object. Multiple service principals can use the same app object.

Service principals are what govern the app connection to Microsoft Entra ID and can be considered the instance of the app in your directory.

![Diagram that shows how application objects and service principals are used in Azure subscriptions.](https://learn.microsoft.com/en-us/training/wwl-azure/design-authentication-authorization-solutions/media/application-service-principals.png)

### Types of service principals

There are three types of service principals that you can use for your organization: application, managed identity, and legacy.

* **Application**: An application service principal is a local representation, or app instance, of a global app object in a single tenant or directory. This service principal is a concrete instance created from the app object that inherits certain properties from the object. The principal is created in each tenant where the app is used, and references the globally unique object. The service principal object defines what the app can do in the specific tenant, who can access the app, and what resources the app can access.

  While an app object is the global representation of your app for use across all tenants, the application service principal is the local representation that's used in a *specific* tenant. The app object serves as the template from which common and default properties are derived for use in creating corresponding service principal objects.
* **Managed identity**: This type of service principal represents a managed identity, which eliminates the need to manage credentials. Managed identities provide an identity for applications to use when connecting to resources that support Microsoft Entra authentication. When a managed identity is enabled, the service principal that represents that managed identity is created in your tenant.

  Common terms for managed identities and service principals:

  + **Client ID**: The unique ID linked to the app and service principal created when you provisioned the identity.
  + **Object ID**: The service principal object of the managed identity.
  + **Azure Instance Metadata Service**: The REST API is enabled when Azure Resource Manager creates a VM. The endpoint is accessible only from within the VM.
* **Legacy**: A legacy service principal represents a legacy app that was created before app registrations were introduced, or an app created through a legacy configuration experience. A legacy service principal can have credentials, service principal names, reply URLs, and other properties that an authorized user can edit. A legacy service principal doesn't have an associated app registration.

### Things to know about application objects and service principals

As you continue to plan the identity strategy for Tailwind Traders, consider these characteristics of app objects and service principals:

* An app can have at most one app object, which is registered in a "home" directory.
* An app can have one or more service principal objects that represent instances of the app in every directory in which it acts.
* An app object has a `1:1` relationship with the software app, and a `1:many` relationship with its service principal object.
* A service principal must be created in each tenant where the app is used. The service principal establishes an identity for sign-in and access to tenant resources.
* A single-tenant app has only one service principal (in its home tenant) created and consented for use during app registration. A multitenant app also has a service principal created in each tenant where the principal is used.
* Managed identity service principals can be granted access and permissions, but they can't be updated or modified directly.
* Legacy service principals can only be used in the tenant where they're created.

### Things to consider when using service principals

Now you're ready to review how you can use managed identities and service principals in your strategy for Tailwind Traders.

* **Consider how to create your application service principals**. A service principal object for an app can be created in different ways:

  + When an app is given permission to access resources in a tenant (upon registration or consent), a service principal object is created.
  + When you register an app by using the Azure portal, a service principal is created automatically.
  + You can create service principal objects in a tenant by using Azure PowerShell, the Azure CLI, Microsoft Graph, and other tools.
* **Consider service principals without managed identities**. Use service principals *without* managed identities when you want to be able to manage the credentials.
* **Consider authentication of external apps to Azure resources**. Authenticate external apps to Azure resources by using service principals.
* **Consider the best practices for requesting permissions**. (Recommended) Review these suggestions for how to build apps that use Microsoft Entra ID to provide sign-in and access tokens for secured endpoints:

  + Only ask for the permissions required for implemented app functionality. Don't request user consent for future application permissions.
  + When you request permissions for app functionality, request the least-privileged access. If an app analyzes a user's email, but it takes no action on the mailbox, you shouldn't request the more permissive `Mail.ReadWrite` permission when the `Mail.Read` permission is sufficient.
  + Apps should gracefully handle scenarios where the user doesn't grant consent to the app when permissions are requested. In the case where an app doesn't receive an access token with the required permissions, the app should explain the situation to the user with options on how to remedy the issue.
* **Consider restricting user consent**. (Microsoft recommended) Restrict user consent to allow users to consent only for apps from verified publishers, and only for the Tailwind Traders permissions you select. For apps that don't meet this policy, centralize the decision-making process to the security and identity administrator team. After end-user consent is disabled or restricted, there are several important considerations to ensure your organization stays secure while still allowing business-critical applications to be used. These steps are crucial to minimize impact on your organization's support team and IT admins, while preventing the use of unmanaged accounts in third-party applications.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (10/13): Design managed identities

[Read in English](#)

# Design managed identities

A common challenge for developers is how to manage secrets and credentials that secure communication between different components of a solution. Managed identities eliminate the need for developers to manage credentials.

Azure managed identity is a feature of Microsoft Entra ID that you can use free of charge. This feature automatically creates identities to allow apps to authenticate with Azure resources and services. Managed identities are available in all editions of Microsoft Entra ID, including the Free edition that comes with an Azure subscription. You can use managed identities in App Service at no extra cost, and with no required configuration.

Managed identities provide an identity for apps to use when connecting to resources that support Microsoft Entra authentication. Apps can use the managed identity to obtain Microsoft Entra tokens. An app might use a managed identity to access resources like Azure Key Vault where developers can store credentials in a secure manner or to access storage accounts.

### Things to know about managed identities

Tailwind Traders is planning on moving apps from on-premises servers to Azure-hosted virtual machines (VMs). Now that you host the apps on VMs in Azure, you can use managed identities. As you plan, consider these characteristics of managed identities:

* A managed identity combines Microsoft Entra authentication and Azure role-based access control (RBAC).
* When you use managed identities, you don't need to rotate credentials or worry about expiring certifications. Azure handles credential rotation and expiration in the background. To configure an app to use a managed identity, you use the provided token to call the service.
* Resources that support system-assigned managed identities allow you to:

  + Enable or disable managed identities at the resource level.
  + Use RBAC roles to grant permissions.
  + Review create, read, update, or delete (CRUD) operations in Azure Activity logs.
  + Review sign-in activity in Microsoft Entra sign-in logs.
* Managed identities can be enabled or disabled on an app at any time.

There are two types of managed identities:

* **System-assigned**: Some Azure services allow you to enable a managed identity directly on a service instance. When you enable a system-assigned managed identity, an identity is created in Microsoft Entra tied to the lifecycle of that service instance. When the resource is deleted, Azure automatically deletes the identity. By design, only that Azure resource can use that identity to request tokens from Microsoft Entra ID.
* **User-assigned**: You can create a managed identity as a standalone Azure resource. Create a user-assigned managed identity and assign it to one or more instances of an Azure service. A user-assigned identity is managed separately from the resources that use it.

### Things to consider when using managed identities

Now you're ready to think about how you're going to implement managed identities for your Tailwind Traders VMs on Azure.

* **Consider your Azure services and your targets**: Build your Tailwind Traders apps with Azure App Service and access Azure Storage, and by using managed identities.

  | Build your app with an Azure service | Access a target without managing credentials |
  | --- | --- |
  | Azure Resources   Azure Virtual Machines   Azure App Service   Azure Functions   Azure Container Instances   Azure Kubernetes Service   Azure Logic Apps   Azure Storage | *Access any target that supports Microsoft Entra authentication*:   - Your applications   - Azure services, such as Azure Key Vault, Azure Storage, Azure SQL, and so on |
* **Consider using system-assigned managed identities**. Implement system-assigned managed identities for Tailwind Traders workloads that are contained within a single Azure resource, or for workloads that need independent identities.
* **Consider choosing user-assigned managed identities**. Choose user-assigned managed identities for workloads that run on multiple resources that can share a single identity. This type of identity is also good for workloads that need preauthorization to a secure resource as part of a provisioning flow. User-assigned identities are suited for workloads with resources that are recycled frequently, but where permissions should stay consistent.
* **Consider the benefits of managed identities for VMs in Azure**. Review these scenarios that highlight the benefits to being able to use managed identities for VMs that are hosted in Azure:

  + You decide to run the Tailwind Traders stock-tracking apps inside an Azure-hosted VM that has an assigned managed identity. This setup allows the app to use an Azure key vault to authenticate without having to store a username and password in code.
  + Once your company migrates your VM from on-premises to Azure, you can remove the hard-coded authentication details from the application code. You want to use the more secure managed identity token for access to Azure resources.
* **Consider Azure Key Vault authentication for Azure resources**. Authenticate managed identities for Azure resources by integrating with Azure Key Vault.

  Your Tailwind Traders app requires service passwords, connection strings, and other secret configuration values to do its job. Storing and handling secret values is risky, and every usage introduces the possibility of leakage. Use Azure Key Vault with managed identities for Azure resources to enable your Azure web app to access secret configuration values easily and securely. You won't need to store any secrets in your source control or configuration.

  Key Vault uses Microsoft Entra ID to authenticate users and apps that try to access a vault. To grant your web app access to a vault, register your app with Microsoft Entra ID to create an identity for the app. After the app has an identity, you can assign it vault permissions. Apps and users authenticate to Key Vault by using a Microsoft Entra authentication token. Getting a token from Microsoft Entra ID requires a secret or certificate because anyone with a token could use the app identity to access all the secrets in the vault.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (11/13): Design for Azure Key Vault

[Read in English](#)

# Design for Azure Key Vault

Direct storage and handling of secrets, encryption keys, and certificates is risky. Every usage introduces the possibility of unintentional data exposure. Azure Key Vault provides a secure storage area for app secrets and data encryption.

Azure Key Vault can help you solve security problems for Tailwind Traders:

* **Manage secrets**. You can securely store and tightly control access to tokens, passwords, certificates, API keys, and other secrets.
* **Manage keys**. Key Vault is a key management solution that lets you easily create and control encryption keys to encrypt corporate data.
* **Manage certificates**. Key Vault is also a service that makes it easy to enroll, manage, and deploy public and private Transport Layer Security/Secure Sockets Layer (TLS/SSL) certificates for use with Azure and internal connected resources.

### Things to know about Azure Key Vault

As CTO for Tailwind Traders, you'd like to know how Azure Key Vault can enhance your current strategy. Consider these characteristics of Key Vault:

* Key Vault is available in two service tiers:

  + **Standard tier** lets you encrypt your data with a software key.
  + **Premium tier** offers hardware security module (HSM)-protected keys.
* You can build access policies with restricted secret access that are tailored to the apps and individuals that need them.
* Sensitive app information can be separated from other configuration and code, which reduces the risk of accidental leaks.
* Centralized secret storage allows required changes to happen in only one place.
* Logging and monitoring in Key Vault helps you understand how and when secrets are accessed.
* Key Vault provides secure access to sensitive information from within your apps:

  + Keys, secrets, and certificates are protected without writing extra code, and you can use these assets from your apps.
  + Customers can own and manage their own keys, secrets, and certificates. Your apps don't own the responsibility or potential liability for customer assets. You can concentrate on providing the core software features for Tailwind Traders apps.
  + Your app can use keys for signing and encryption while keeping key management external from the app.
  + You can manage credentials like passwords, access keys, and shared access signature tokens by storing them in Key Vault as secrets.

### Things to consider when using Azure Key Vault

You're on your last step in planning how to implement authentication and authorization for Tailwind Traders. Consider how Azure Key Vault can be used to manage user passwords, certificates, API keys, and other secrets.

* **Consider using separate key vaults**. Key vaults define security boundaries for stored secrets. Grouping secrets into the same vault increases the *blast radius* of a security event. Consider what secrets a specific application should have access to, and then separate your key vaults based on this delineation. Separating key vaults by application is the most common boundary.
* **Consider access to the key vault**. Secure access to your key vaults by allowing only authorized applications and users. Here are some suggestions.

  + Create access policies for every vault.
  + Use the principle of least privilege access to grant access.
  + Turn on firewall and virtual network service endpoints.
* **Consider data protection for your key vault**. Turn on [soft delete and purge protection](/en-us/azure/key-vault/general/key-vault-recovery?tabs=azure-portal#what-are-soft-delete-and-purge-protection) to protect your key vault data.

  + **Soft delete** is designed to prevent accidental deletion of your key vault and keys, secrets, and certificates stored inside key vault. Think of soft-delete like a recycle bin.
  + **Purge protection** Purge protection is designed to prevent the deletion of your key vault, keys, secrets, and certificates by a malicious insider. Think of the key vault as a recycle bin with a time based lock. You can recover items at any point during the configurable retention period.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (12/13): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders is planning on making some significant changes to their identity and access management solution. They ask for your assistance on some recommendations and questions. Here are the specific requirements.

* **Device access to company applications**. The CTO agreed to allow some level of device access. Employees at the companyâs retail stores require access to certain company applications. This access, however, should be restricted to only approved devices.
* **Company reorganization**. A company-wide reorganization affects many employees. These employees are now in new roles. The IT team needs to ensure users have the correct access based on their new jobs.
* **External developer accounts**. A new development project requires external software developers to access company data files. The IT team needs to create user accounts for approximately five developers.
* **User sign-in attempts**. A recent audit of user sign-ins attempts revealed anonymous IP addresses and unusual locations. The IT team wants to require multifactor authentication for these attempted sign-ins.

### Answer the following questions

Choose the best response for each of the questions.

---

1.

How can Tailwind Traders permit employees at their retail stores to access company apps from approved tablet devices only?

Single sign-on (SSO).

Conditional access.

Multifactor authentication (MFA).

2.

What should Tailwind Traders do to ensure employees have the correct permissions for their job role?

Create a conditional access policy.

Review each user's role-based access control (RBAC) permissions.

Require an access review.

3.

What should Tailwind Traders do to give access to their partner developers?

Use AD Connect to bring in the developer accounts.

Ask the developers to sign in with a social identification like Google, LinkedIn, or Facebook.

Invite the developers as guest users to their directory.

4.

What solution would be best for user sign-in attempt requirement?

Create a user risk policy.

Create a sign-in risk policy.

Require an access review.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/3): Design authentication and authorization solutions

### Unit (13/13): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to design with authentication and authorization in mind. You reviewed different strategies for implementing managed identities and access control for your applications.

You discovered how role-based access control and conditional access help to support identity protection. You studied the advantages of using business-to-business solutions with Microsoft Entra B2B versus business-to-customer solutions with Azure AD B2C. You explored how service principals for applications work with managed identities. You learned how to conduct access reviews, and how to design a solution that uses Azure Key Vault.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to `copilot.microsoft.com`. Take a few minutes to try these prompts and extend your learning with Copilot.

* Summarize the different identity and access management features of Entra ID. Identify the different Entra ID licenses and which features are provided in each licensing model.
* Review the different authentication methods for Azure hosted applications. Provide more details on managed identities and how they work.
* What is the Azure key vault? Provide examples where you would use a key vault.

## Learn more with Azure documentation

* Read about [Microsoft Entra ID](https://azure.microsoft.com/services/active-directory/).
* Research business-to-customer solutions with [Azure AD B2C](/en-us/azure/active-directory-b2c/overview).
* Get more information about [Azure role-based access control (RBAC)](/en-us/azure/role-based-access-control/overview).
* Review how [conditional access is used in Microsoft Entra ID](/en-us/azure/active-directory/conditional-access/overview).
* Go in depth with [Microsoft Entra ID Protection](/en-us/azure/active-directory/identity-protection/overview-identity-protection).
* Implement [Microsoft Entra access reviews](/en-us/azure/active-directory/governance/access-reviews-overview).

## Learn more with self-paced training

* Plan, implement, and administer [conditional access](/en-us/training/modules/plan-implement-administer-conditional-access/).
* Design, develop, and manage [access reviews](/en-us/training/modules/plan-implement-manage-access-review/).
* Learn how to [add and delete users in Microsoft Entra ID](/en-us/training/modules/manage-users-and-groups-in-aad/).

---


## Module (3/3): Design a solution to log and monitor Azure resources

> **Context**: Module (3/3): Design a solution to log and monitor Azure resources

### Unit (1/7): Introduction

[Read in English](#)

# Introduction

In this module, we explore the monitoring solutions available in Azure. We assess Azure Monitor and its features, such as Application Insights and Azure Monitor Logs (Log Analytics) to analyze infrastructure and application performance and availability.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-to-log-monitor-azure-resources/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. The company operates retail hardware stores across the globe and online.

As you work through this module, suppose you work for Tailwind Traders, and they're moving their systems to Azure with a mixture of IaaS and PaaS services. In the current environment, the organization had several instances where application performance was degraded, or systems became entirely unavailable. There was an extended delay to identify and resolve the issues. This situation affected the customer's ability to access their accounts and led to poor user satisfaction.

The organization wants to design a monitoring strategy that performs full-stack monitoring across all solutions that it uses. There should also be insights and alerting into the collected data. The organization wants to quickly identify and minimize poor performance and system failures in the future. The practice of continuous monitoring must include analysis of platform metrics and logs to get visibility into the health and performance of services that are part of the architecture.

## Learning objectives

In this module, you learn how to:

* Design for Azure Monitor data sources.
* Design for Azure Monitor Logs (Log Analytics) workspaces.
* Design for Azure Workbooks and Azure Insights.
* Design for Azure Data Explorer.

## Skills measured

The content in the module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design identity, governance, and monitoring solutions

* Design a solution for logging and monitoring

  + Recommend a logging solution.
  + Recommend a solution for routing logs.
  + Recommend a monitoring solution.

## Prerequisites

* Conceptual knowledge of monitoring and logging.
* Working experience with monitoring and logging cloud environments.

---

> **Context**: Module (3/3): Design a solution to log and monitor Azure resources

### Unit (2/7): Design for Azure Monitor data sources

[Read in English](#)

# Design for Azure Monitor data sources

Azure Monitor is based on a [common monitoring data platform](/en-us/azure/azure-monitor/data-platform) that enables you to view, analyze, and work with data gathered from your resources. The platform offers many features that support two primary components: **Logs** and **Metrics**.

[Azure Monitor Logs](/en-us/azure/azure-monitor/logs/data-platform-logs) lets you collect and organize data from resources that you monitor. You configure what data is gathered and organized on the platform. Other features in Azure Monitor automatically store their data in Logs. You can use the stored data with your collected data to help monitor the performance of your environment.

[Azure Monitor Metrics](/en-us/azure/azure-monitor/essentials/data-platform-metrics) captures numerical data from your monitored resources and stores the results in a time-organized database. Metrics are collected at intervals you specify. You can use metrics to check how your system is performing at a particular time or under certain circumstances.

Azure Monitor collects many different data sources.

![Diagram that shows sources of monitoring data for Azure Monitor.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-to-log-monitor-azure-resources/media/azure-monitor-source.png)

As the CTO for Tailwind Traders, think about your environment. What sources of monitoring data do you want to collect? What analysis or other actions might you want to take on your collected data?

### Things to know about Azure Monitor

As you develop your monitoring plan, consider these characteristics of Azure Monitor.

* Data from multiple resources can be collected into Azure Monitor and analyzed together by using a common set of tools.
* Logs enable complex analysis by using log queries.
* Metrics support near-real-time scenarios like priority alerts and responding to critical issues.
* Monitoring data can be sent to other locations to support certain scenarios, such as tracking and reporting.
* Sources of monitoring data from Azure applications can be organized into tiers, and each tier can be accessed in different ways.

  + The highest tiers are for your application itself.
  + The lower tiers are components of the Azure platform.

For more information about data locations and data access, see [Monitoring data locations in Azure](/en-us/azure/azure-monitor/monitor-reference).

### Things to consider when using Azure Monitor

You reviewed how Azure Monitor uses Logs and Metrics. Now consider how to implement these features in your monitoring solution for Tailwind Traders.

* **Consider data sources and data access**. Identify what Tailwind Traders resources to monitor. Azure Monitor collects data automatically from a range of components, and the data is accessed in various ways:

  + **Windows events**. Information sent to the Windows event logging system, including sysmon events.
  + **Performance counters**. Numerical values measuring performance of different aspects of operating system and workloads.
  + **Syslog**. Information sent to the Linux event logging system.
  + **Text Log**. Information sent to a text log file on a local disk.
  + **JSON log**. Information sent to a JSON log file on a local disk.
  + **IIS logs**. Internet Information Service (IIS) logs from the local disk of Windows machines.
* **Consider queries on Logs data**. Write log queries to analyze your collected data for Tailwind Traders. For more information about log queries, see [Log queries in Azure Monitor](/en-us/azure/azure-monitor/logs/log-query-overview).
* **Consider alerts based on Logs and Metrics data**. Set up alert rules based on Logs data to be proactively notified about system issues. Use Metrics data to identify when critical Tailwind Traders issues occur, such as values that exceed defined limits.
* **Consider Metrics Explorer to analyze metrics interactively**. Define metrics to monitor about your Tailwind Traders resources, such as peak usage rates, access information, workloads, or incident scenarios. Use the Metrics Explorer to investigate the collected data. For more information about log queries, see [Advanced features of Metrics Explorer](/en-us/azure/azure-monitor/essentials/metrics-charts).

---

> **Context**: Module (3/3): Design a solution to log and monitor Azure resources

### Unit (3/7): Design for Azure Monitor Logs (Log Analytics) workspaces

[Read in English](#)

# Design for Azure Monitor Logs (Log Analytics) workspaces

Azure Monitor stores [log](/en-us/azure/azure-monitor/logs/data-platform-logs) data in an Azure Monitor Logs (Log Analytics) workspace. A workspace is an Azure resource that serves as an administrative boundary or geographic location for data storage. The workspace is also a container where you collect and aggregate data.

While you can deploy one or more workspaces in your Azure subscription, you should ensure your initial deployment follows Microsoft guidelines. The workspace should provide a cost effective, manageable, and scalable deployment that meets your organization's needs.

### Things to know about Azure Monitor Logs workspaces

Review these characteristics of Azure Monitor Logs workspaces and consider how they can contribute to your monitoring solution for Tailwind Traders.

* In a workspace, you can isolate data by granting different users access rights following Microsoft recommended design strategies.
* Data in an Azure Monitor Logs workspace is organized into tables. Each table stores different kinds of data and has its own unique set of properties based on the resource that's generating the data. Most data sources write to their own tables in an Azure Monitor Logs workspace.
* A workspace enables you to configure settings like [pricing tier](/en-us/azure/azure-monitor/logs/manage-cost-storage), [retention](/en-us/azure/azure-monitor/logs/manage-cost-storage#log-data-retention-and-archive), and [data capping](/en-us/azure/azure-monitor/logs/daily-cap) based on administrative boundaries or geographic locations.
* With Azure role-based access control (Azure RBAC), you can grant users and groups only the amount of access they need to work with monitoring data in a workspace. You can align the user access control with your IT organization operating model by using a single workspace to store collected data enabled on all resources.
* Workspaces are hosted on physical clusters. By default, the system creates and manages these clusters. If your system ingests more than 500 GB of data per day, you create your own dedicated clusters for your workspaces to support greater control and higher ingestion rate.

### Things to consider when using Azure Monitor Logs workspaces

Now you're ready to review considerations for designing with Azure Monitor Logs workspaces in the Tailwind Traders architecture.

* **Consider your access control strategy**. As you plan for how many workspaces to use in the Tailwind Traders organization, consider these potential requirements:

  + Is your organization a global company? Do you need log data stored in specific regions for data sovereignty or compliance reasons?
  + Does your architecture use Azure? Do you want to avoid outbound data transfer charges by having a workspace in the same region as the Azure resources it manages?
  + Does the system support multiple departments or business groups? Each group should access their data and not the data of others. Also, there's no business requirement for a consolidated cross department or business group view.
* **Consider deployment model options**. Most IT organizations use a centralized, decentralized, or hybrid model for their architecture. Consider these common workspace deployment models, and how they might work for the Tailwind Traders organization:

  | Deployment | Description |
  | --- | --- |
  | **Centralized** | All logs are stored in a central workspace and administered by a single team. Azure Monitor provides differentiated access per-team. In this scenario, it's easy to manage, search across resources, and cross-correlate logs. The workspace can grow significantly depending on the amount of data collected from multiple resources in your subscription. Extra administrative overhead is needed to maintain access control to different users. This model is known as *hub and spoke*. |
  | **Decentralized** | Each team has their own workspace created in a resource group they own and manage. Log data is segregated per resource. In this scenario, the workspace can be kept secure and access control is consistent with resource access. A disadvantage of this module is that it can be difficult to cross-correlate logs. Users who need a broad view of many resources can't analyze the data in a meaningful way. |
  | **Hybrid** | A hybrid approach can complicate security audit compliance requirements. Many organizations implement both deployment models in parallel. The hybrid design commonly results in a complex, expensive, and hard-to-maintain configuration with gaps in logs coverage. |
* **Consider access mode**. Plan for how your users can access Azure Monitor Logs workspaces and define the scope of data they can access. Tailwind Traders users have two options for accessing their data:

  | Access mode | Description |
  | --- | --- |
  | *Workspace-context* | A user can review all logs in the workspace for which they have permission. Queries are scoped to all data in all tables in the workspace. Logs are accessed with the workspace as the scope by selecting **Logs** from the **Azure Monitor** menu in the Azure portal. |
  | *Resource-context* | A user accesses the workspace for a particular resource, resource group, or subscription. By selecting **Logs** from a resource menu in the Azure portal, they can view logs for only resources in all tables for which they have access. Queries are scoped to only data associated with that resource. This mode also enables granular Azure RBAC. |
* **Consider Azure RBAC and workspaces**. Control which users have access to which resources according to their workspace associations. You might grant access to the team responsible for Tailwind Traders infrastructure services hosted on Azure Virtual Machines. You can give the team access to only the logs generated by the Virtual Machines. This approach follows the new resource-context log model. The basis for this model is for every log record emitted by an Azure resource. Logs are forwarded to a central workspace that respects scoping and Azure RBAC based on the resources.
* **Consider scale and ingestion volume rate limit**. Azure Monitor is a high scale data service that serves thousands of customers sending petabytes of data each month at a growing pace. Workspaces aren't limited in their storage space and can grow to petabytes of data. There's no need to split workspaces due to scale.

### Recommendations

As you consider your options for implementing Azure Monitor Logs workspaces and access control in your monitoring and logging solution, review these recommendations. This scenario shows a recommended design for a single workspace in your IT organization's subscription.

[![Diagram that shows how to design an Azure Monitor Logs deployment.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-to-log-monitor-azure-resources/media/workspace-design-expanded.png)](../../wwl-azure/design-solution-to-log-monitor-azure-resources/media/workspace-design-expanded.png#lightbox)

The workspace doesn't require data sovereignty or regulatory compliance. The workspace doesn't need to map to the regions where your resources are deployed. Your organization's security and IT admin teams can take advantage of the improved integration with Azure access management and more secure access control.

All resources, monitoring solutions, and insights like Application Insights and virtual machine insights are configured to forward their collected log data to the IT organization's centralized shared workspace. Log data from the supporting infrastructure and apps maintained by different teams is also sent to the centralized shared workspace.

Users on each team are granted access to logs for resources for which they have access.

After you deploy your workspace architecture, you can enforce this same model on Azure resources with [Azure Policy](/en-us/azure/governance/policy/overview). You can define policies and ensure compliance with your Azure resources, so they send all their resource logs to a particular workspace. By using Azure Virtual Machines or Virtual Machine Scale Sets, you can use existing policies that evaluate workspace compliance and report results, or customize to remediate if noncompliant.

---

> **Context**: Module (3/3): Design a solution to log and monitor Azure resources

### Unit (4/7): Design for Azure Workbooks and Azure insights

[Read in English](#)

# Design for Azure Workbooks and Azure insights

Azure Workbooks is a feature of Azure Monitor. Workbooks provide a flexible canvas for data analysis and the creation of rich visual reports within the Azure portal. Customers use Workbooks to explore the usage of an app, to do root cause analysis, put together an operational playbook, and many other tasks.

The real power of Workbooks is the ability to combine data from disparate sources within a single report. You can create composite resource views or joins across resources enabling richer data and insights that would otherwise be impossible.

### Things to know about Azure Workbooks

Tailwind Traders would like to use Azure Workbooks in its monitoring strategy. Think about how the following characteristics of Workbooks.

* Azure Workbooks lets you tap into multiple data sources from across Azure and combine them into unified interactive experiences.
* Authors of workbooks can transform ingested data to provide insights into the availability, performance, usage, and overall health of the underlying components.
* You can analyze performance logs from virtual machines to identify high CPU or low memory instances and display the results as a grid in an interactive report.
* Workbooks are currently compatible with the following data sources:

  + [Logs](/en-us/azure/azure-monitor/visualize/workbooks-data-sources)
  + [Metrics](/en-us/azure/azure-monitor/visualize/workbooks-data-sources)
  + [Azure Resource Graph](/en-us/azure/azure-monitor/visualize/workbooks-data-sources)
  + [Alerts](/en-us/azure/azure-monitor/visualize/workbooks-data-sources)
  + [Workload Health](/en-us/azure/azure-monitor/visualize/workbooks-data-sources)
  + [Azure Resource Health](/en-us/azure/azure-monitor/visualize/workbooks-data-sources)
  + [Azure Data Explorer](/en-us/azure/azure-monitor/visualize/workbooks-data-sources)

### Azure insights and Workbooks

The reputation of your organization depends on the performance, reliability, and security of its systems. It's critical to monitor your systems closely to identify any performance problems or attacks before they can affect users. If your payment system can't process user transactions during a high-volume holiday sales period, your customers might lose confidence in your business.

For an effective monitoring solution, combine Azure insights about your resources and apps with Azure Workbooks.

### Things to know about Azure insights

Azure insights can help you identify performance issues in the Tailwind Traders architecture. Consider these characteristics about insights:

* Azure insights provide a customized monitoring experience for particular applications and services.
* Azure insights collect and analyze both logs and metrics.
* Many insights are provided as features of Azure Monitor. Here are some examples:

  | Insight | Description |
  | --- | --- |
  | [Application Insights](/en-us/azure/azure-monitor/app/app-insights-overview) | Monitor your live web application on any platform by using this extensible Application Performance Management (APM) service that's available in Azure Monitor. |
  | [Container insights](/en-us/azure/azure-monitor/containers/container-insights-overview) | Check the performance of container workloads deployed to either Azure Container Instances or managed Kubernetes clusters hosted on Azure Kubernetes Service (AKS). |
  | [Networks insights](/en-us/azure/azure-monitor/insights/network-insights-overview) | Obtain comprehensive information on the health and metrics for all your network resources. Use the advanced search capability to identify resource dependencies. Searching by your website name to locate resources that host your website. |
  | [Resource group insights](/en-us/azure/azure-monitor/insights/resource-group-insights) | Triage and diagnose any problems your individual resources encounter, while offering context as to the health and performance of the resource group as a whole. |
  | [Virtual machine insights](/en-us/azure/azure-monitor/vm/vminsights-overview) | Monitor your Azure Virtual Machines, Virtual Machine Scale Sets, and other virtual machines. Analyze the performance and health of your Windows and Linux Virtual Machines, and monitor their processes and dependencies on other resources and external processes. |
  | [Azure Cache for Redis insights](/en-us/azure/azure-monitor/insights/redis-cache-insights-overview) | Review a unified, interactive report of overall performance, failures, capacity, and operational health. |
  | [Azure Cosmos DB insights](/en-us/azure/azure-monitor/insights/cosmosdb-insights-overview) | Get information on the overall performance, failures, capacity, and operational health of all your Azure Cosmos DB resources in a unified interactive experience. |
  | [Azure Key Vault insights](/en-us/azure/azure-monitor/insights/key-vault-insights-overview) | Monitor your key vaults by using a unified report of your Key Vault requests, performance, failures, and latency. |
  | [Azure Storage insights](/en-us/azure/storage/common/storage-insights-overview?toc=/azure/azure-monitor/toc.json) | Do comprehensive monitoring of your Storage accounts via a unified report of your Storage performance, capacity, and availability. |

### Things to consider when using Azure insights and Workbooks

Tailwind Traders is interested in using Azure insights and Workbooks in their monitoring strategy. What recommendations would you suggest based on their Azure environment and business needs? Consider these points as you prepare your plan.

* **Consider Azure Workbooks**. Explore how Tailwind Traders apps can be used with Azure Workbooks. Investigate the root cause analysis of incidents, and put together an operational playbook for your team.
* **Consider Azure insights and data analysis**. Include Azure insights for a custom monitoring experience for Tailwind Traders apps and services. Review insights about your network, VMs, and other Azure resources. Collect Logs and Metrics data from Workbooks and analyze the data.
* **Consider combined data sources and visual reporting**. Combine data from Tailwind Traders sources in a single report. Create composite resource views for more robust data and greater insights. Prepare rich visual reports within the Azure portal.

---

> **Context**: Module (3/3): Design a solution to log and monitor Azure resources

### Unit (5/7): Design for Azure Data Explorer

[Read in English](#)

# Design for Azure Data Explorer

[Azure Data Explorer](/en-us/azure/data-explorer/data-explorer-overview) is a platform for big data that helps you analyze high volumes of data in near real time. Azure Data Explorer comes equipped with features to help you configure an end-to-end solution for ingesting and managing your data, running queries, and generating visualizations.

### Things to know about Azure Data Explorer

Consider these characteristics of Azure Data Explorer that can help enhance your monitoring solution for Tailwind Traders.

* Azure Data Explorer is a fast and highly scalable data exploration service for log and telemetry data.
* Azure Data Explorer helps you handle multiple data streams, so you can collect, store, and analyze your data from all resources.
* Analyze large volumes of diverse data from any data source, such as websites, applications, IoT devices, and more.
* Use Azure Data Explorer for diagnostics, monitoring, reporting, machine learning, and other analytics tasks.

### Things to consider when using Azure Data Explorer

The following diagram shows a hybrid end-to-end monitoring solution integrated with Microsoft Sentinel and Azure Monitor. This configuration ingests streamed and batched logs from multiple sources, on-premises, or any cloud within an enterprise ecosystem. Consider how this solution could be implemented in the Tailwind Traders architecture to monitor various logs.

[![Diagram of an end-to-end monitoring solution integrated with Azure Monitor for ingesting streamed and batched logs from diverse sources.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-to-log-monitor-azure-resources/media/azure-data-explorer.png)](../../wwl-azure/design-solution-to-log-monitor-azure-resources/media/azure-data-explorer-expanded.png#lightbox)

* **Consider native capabilities in Azure Monitor**. Implement the native capabilities of Azure Monitor to monitor Tailwind Traders IT assets, run and monitor tasks from the dashboard, and set up alerts to ingest logs from VMs and services.
* **Consider features of Microsoft Sentinel**. Combine features provided by Microsoft Sentinel and Azure Monitor with Azure Data Explorer to build a flexible and cost-optimized end-to-end monitoring solution for Tailwind Traders.
* **Consider advantages of Azure Data Explorer**. Take advantage of the flexibility and control offered by Azure Data Explorer for all aspects and types of logs in the following scenarios:

  + Microsoft Sentinel and Azure Monitor SaaS solutions don't offer out-of-the-box support for certain scenarios like application trace logs. You can use Azure Data Explorer to provide monitoring support for all aspects and for all types of logs for Tailwind Traders.
  + Azure Data Explorer provides greater flexibility for building quick and easy near-real-time analytics dashboards, pattern recognition, and [time series analysis](/en-us/azure/data-explorer/time-series-analysis). The tool supports granular role-based access control, [anomaly detection and forecasting](/en-us/azure/data-explorer/anomaly-detection), and machine learning.
  + Azure Data Explorer is well integrated with ML services, such as Databricks and Azure Machine Learning. You can build models for Tailwind Traders by using other tools and services, and export ML models to Azure Data Explorer for scoring data.
  + Azure Data Explorer supports long data retention in a cost effective manner.
  + Azure Data Explorer, as a unified big data analytics platform, allows you to build advanced analytics scenarios. You can have a centralized Tailwind Traders repository for different types of logs.

---

> **Context**: Module (3/3): Design a solution to log and monitor Azure resources

### Unit (6/7): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders has several workloads that are being migrated to Azure. It's important that you design logging and monitoring for the workloads based on the following requirements:

* **Host all logs in a single location**. Tailwind Traders has one team that's responsible for designing the logging and monitoring strategy for all workloads in Azure. This team needs a solution that's easy to manage, enables them to search across resources, and lets them cross-correlate logs.
* **Report user activity within the tenant**. The security team requires access to the history of every event in the tenant.
* **Measure user experience and analyze user behavior**. The reputation of the company depends on the performance, reliability, and security of its systems. It's critical to monitor your systems closely to identify any performance problems or attacks before they can affect users.

### Answer the following questions

Choose the best response for each of the questions.

---

1.

Which Log Analytics workspace deployment model **best** supports the company need to host all logs in a single location?

Decentralized

Centralized

Hybrid

2.

What solution should be used to log user activity?

Virtual machines insights

Azure Monitor alerts

Microsoft Entra audit logs

3.

What monitoring tool should be used to measure user experience and analyze user behavior for all external facing applications?

Azure Application Insights

Azure Monitor container insights

Azure Monitor activity log

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/3): Design a solution to log and monitor Azure resources

### Unit (7/7): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to design a solution to log and monitor Azure resources. You reviewed data sources for Azure Monitor and the two primary components of the platform, Logs and Metrics. You discovered how Logs and Metrics data can be collected, analyzed, viewed, and acted upon to support different scenarios. You explored how to use workspaces to monitor data with Azure Monitor Logs (Log Analytics). You designed a strategy to use Azure Workbooks, Application Insights, and Azure Data Explorer to analyze infrastructure and application performance and availability.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* Provide a step-by-step guide for recommending an Azure monitoring and alerting solution. Use the Well Architected Framework as a source.
* What is centralized versus decentralized Azure monitoring? How would I decide between the two methods?
* Review the different Azure auditing solutions that are available. Provide usage cases for each solution.

## Learn more with Azure documentation

* Read about [sources of data in Azure Monitor](/en-us/azure/azure-monitor/data-sources).
* Review [infrastructure metrics and logs in Azure Architecture Center](/en-us/azure/architecture/framework/scalability/monitor-infrastructure).
* Monitor for [performance efficiency in Azure Architecture Center](/en-us/azure/architecture/framework/scalability/monitor).
* Explore your data with [Azure Data Explorer](/en-us/azure/data-explorer/data-explorer-overview).

## Learn more with self-paced training

* Get an [introduction to Azure Data Explorer](/en-us/training/modules/intro-to-azure-data-explorer/intro-to-azure-data-explorer/).

---

