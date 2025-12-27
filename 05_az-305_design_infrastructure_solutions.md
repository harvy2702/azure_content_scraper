# Learning Path: AZ-305: Design infrastructure solutions

Source: https://learn.microsoft.com/en-us/training/paths/design-infranstructure-solutions/

## Table of Contents

- [Module (1/4): Design an Azure compute solution](#module-14-design-an-azure-compute-solution)
  - [Unit (1/11): Introduction](#unit-111-introduction)
  - [Unit (2/11): Choose an Azure compute service](#unit-211-choose-an-azure-compute-service)
  - [Unit (3/11): Design for Azure Virtual Machines solutions](#unit-311-design-for-azure-virtual-machines-solutions)
  - [Unit (4/11): Design for Azure Batch solutions](#unit-411-design-for-azure-batch-solutions)
  - [Unit (5/11): Design for Azure App Service solutions](#unit-511-design-for-azure-app-service-solutions)
  - [Unit (6/11): Design for Azure Container Instances solutions](#unit-611-design-for-azure-container-instances-solutions)
  - [Unit (7/11): Design for Azure Kubernetes Service solutions](#unit-711-design-for-azure-kubernetes-service-solutions)
  - [Unit (8/11): Design for Azure Functions solutions](#unit-811-design-for-azure-functions-solutions)
  - [Unit (9/11): Design for Azure Logic Apps solutions](#unit-911-design-for-azure-logic-apps-solutions)
  - [Unit (10/11): Module assessment](#unit-1011-module-assessment)
  - [Unit (11/11): Summary and resources](#unit-1111-summary-and-resources)
- [Module (2/4): Design an application architecture](#module-24-design-an-application-architecture)
  - [Unit (1/11): Introduction](#unit-111-introduction)
  - [Unit (2/11): Describe message and event scenarios](#unit-211-describe-message-and-event-scenarios)
  - [Unit (3/11): Design a messaging solution](#unit-311-design-a-messaging-solution)
  - [Unit (4/11): Design an Azure Event Hubs messaging solution](#unit-411-design-an-azure-event-hubs-messaging-solution)
  - [Unit (5/11): Design an event-driven solution](#unit-511-design-an-event-driven-solution)
  - [Unit (6/11): Design a caching solution](#unit-611-design-a-caching-solution)
  - [Unit (7/11): Design API integration](#unit-711-design-api-integration)
  - [Unit (8/11): Design an automated app deployment solution](#unit-811-design-an-automated-app-deployment-solution)
  - [Unit (9/11): Design an app configuration management solution](#unit-911-design-an-app-configuration-management-solution)
  - [Unit (10/11): Module assessment](#unit-1011-module-assessment)
  - [Unit (11/11): Summary and resources](#unit-1111-summary-and-resources)
- [Module (3/4): Design network solutions](#module-34-design-network-solutions)
  - [Unit (1/10): Introduction](#unit-110-introduction)
  - [Unit (2/10): Recommend a network architecture solution based on workload requirements](#unit-210-recommend-a-network-architecture-solution-based-on-workload-requirements)
  - [Unit (3/10): Design patterns for Azure network connectivity services](#unit-310-design-patterns-for-azure-network-connectivity-services)
  - [Unit (4/10): Design outbound connectivity and routing](#unit-410-design-outbound-connectivity-and-routing)
  - [Unit (5/10): Design for on-premises connectivity to Azure Virtual Network](#unit-510-design-for-on-premises-connectivity-to-azure-virtual-network)
  - [Unit (6/10): Choose an application delivery service](#unit-610-choose-an-application-delivery-service)
  - [Unit (7/10): Design for application delivery services](#unit-710-design-for-application-delivery-services)
  - [Unit (8/10): Design for application protection services](#unit-810-design-for-application-protection-services)
  - [Unit (9/10): Module assessment](#unit-910-module-assessment)
  - [Unit (10/10): Summary and resources](#unit-1010-summary-and-resources)
- [Module (4/4): Design migrations](#module-44-design-migrations)
  - [Unit (1/10): Introduction](#unit-110-introduction)
  - [Unit (2/10): Evaluate migration with the Cloud Adoption Framework](#unit-210-evaluate-migration-with-the-cloud-adoption-framework)
  - [Unit (3/10): Describe the Azure migration framework](#unit-310-describe-the-azure-migration-framework)
  - [Unit (4/10): Assess your on-premises workloads](#unit-410-assess-your-on-premises-workloads)
  - [Unit (5/10): Select a migration tool](#unit-510-select-a-migration-tool)
  - [Unit (6/10): Migrate your structured data in databases](#unit-610-migrate-your-structured-data-in-databases)
  - [Unit (7/10): Select an online storage migration tool for unstructured data](#unit-710-select-an-online-storage-migration-tool-for-unstructured-data)
  - [Unit (8/10): Migrate offline data](#unit-810-migrate-offline-data)
  - [Unit (9/10): Module assessment](#unit-910-module-assessment)
  - [Unit (10/10): Summary and resources](#unit-1010-summary-and-resources)

---


## Module (1/4): Design an Azure compute solution

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (1/11): Introduction

[Read in English](#)

# Introduction

In this module, we explore AI-ready compute solutions available in Azure. We look at Azure Virtual Machines, Azure Logic Apps, Azure App Service, Azure Functions, Azure Kubernetes Service, and other options. Some compute solutions support serverless scenarios, while other solutions work well with virtual machines and containers. We examine fast, scalable, flexible solution options to add compute power to your infrastructure.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/tailwind-traders-logo.png)

Tailwind Traders is a fictitious home improvement retailer. The company operates retail hardware stores across the globe and online.

As you work through this module, suppose you work for Tailwind Traders. The management team needs your input on several development projects that need to migrate to the cloud. There are also several new projects that should be optimized for the cloud. The departmental budgets are tight. It's important to select the right compute technology for each project. Ideally, you'd like to create and configure compute resources for each project, and pay only for the resources and services used.

## Learning objectives

In this module, you learn how to:

* Choose an Azure compute service.
* Design for Azure virtual machines solutions.
* Design for Azure Batch solutions.
* Design for Azure Functions solutions.
* Design for Azure Logic Apps solutions.
* Design for Azure Container Instances solutions.
* Design for Azure App Service solutions.
* Design for Azure Kubernetes Service solutions.

## Skills measured

The content in the module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design infrastructure solutions

* Design for compute solutions

  + Specify components of a compute solution based on workload requirements.
  + Recommend a virtual machine-based solution.
  + Recommend a container-based solution.
  + Recommend a serverless-based solution.
  + Recommend a compute solution for batch processing.

## Prerequisites

* Conceptual knowledge of Azure compute solutions.
* Working experience with virtual machines, containers, and app service.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (2/11): Choose an Azure compute service

[Read in English](#)

# Choose an Azure compute service

Azure offers several compute services. *Compute* refers to the hosting model for the computing resources that your applications run on. Azure provides a decision [flowchart](/en-us/azure/architecture/guide/technology-choices/compute-decision-tree) with high-level guidance for how to select the appropriate Azure compute service for your scenario.

Note

The following diagram only shows the Azure services described in this module.

The output from this decision flowchart is a **starting point** for your planning. You need to do a detailed evaluation of the services to determine exactly which solution meets your requirements. As you work through this module, refer to this diagram to become familiar with the considerations and options.

![Diagram that shows considerations and options for Azure compute solutions.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/compute-flowchart.png)

### Things to know about Azure compute services

Let's take a quick look at the Azure compute services we review in this module.

* **Azure Virtual Machines**: Deploy and manage virtual machines inside an Azure virtual network.
* **Azure Batch**: Apply this managed service to run large-scale parallel and high-performance computing (HPC) applications.
* **Azure App Service**: Host web apps, mobile app backends, RESTful APIs, or automated business processes with this managed service.
* **Azure Functions**: Use this managed service to run code in the cloud, without worrying about the infrastructure.
* **Azure Logic Apps**: Configure this cloud-based *platform* to create and run automated workflows similar to capabilities in Azure Functions.
* **Azure Container Instances**: Run containers in Azure in a fast and simple manner without creating virtual machines or relying on a higher-level service.
* **Azure Kubernetes Service (AKS)**: Run containerized applications with this managed Kubernetes service.

### Things to consider when choosing Azure compute services

As you begin to compare Azure compute services to choose your infrastructure solution for Tailwind Traders, there are several implementation points to think about.

* Architecture and infrastructure requirements.
* Support for new workload scenarios, like HPC applications.
* Required hosting options, including platform, infrastructure, and functions.
* Support for migrations, such as cloud-optimized or lift and shift.

#### Workloads and architecture

When you plan for new instances of Azure services and new workloads, consider the following scenarios.

* **Control**: Determine if you require full control over installed software and applications.
* **Workloads**: Consider the workloads you need to support, such as **HPC workloads** or **event-driven workloads**.
* **Architecture**: Think about what architecture best supports your infrastructure, including **microservice**, **full-fledged orchestration**, and **serverless**.

#### Migrations

An important consideration for your compute service involves analyzing the migration capabilities.

* **Cloud optimized**: To migrate to the cloud and refactor applications to access cloud-native features, consider compute services that are cloud-optimized.
* **Lift and shift**: For lift and shift workload migrations, consider compute services that don't require application redesigns or code changes.
* **Containerized**: In your migration planning, consider whether your compute service needs to support containerized applications, or commercial off the shelf (COTS) apps.

#### Hosting

The [hosting option](/en-us/azure/security/fundamentals/shared-responsibility) of your compute solution determines the developer and cloud provider responsibilities. Azure offers three hosting options across the compute services.

![Diagram that highlights the developer and cloud provider responsibilities for infrastructure and platform services.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/host-infrastructures.png)

* **[Software-as-a-Service (SaaS)](https://azure.microsoft.com/resources/cloud-computing-dictionary/what-is-saas)** delivers software applications over the internet, on a subscription basis. Users can access these applications via a web browser without needing to manage the underlying infrastructure or application software. Microsoft 365 is an example of a SaaS solution, providing cloud-based productivity tools like Word, Excel, Outlook, and Teams.
* **[Platform-as-a-Service (PaaS)](https://azure.microsoft.com/resources/cloud-computing-dictionary/what-is-paas)** provides a managed hosting environment where developers can build, deploy, and manage applications without worrying about the underlying infrastructure. Azure handles the infrastructure, maintenance, and scalability, allowing developers to focus on writing code. Examples of Azure PaaS offerings include Azure App Services, Azure Functions, and Azure SQL Database.
* **[Infrastructure-as-a-Service (IaaS)](https://azure.microsoft.com/overview/what-is-iaas/)** provides virtualized computing resources over the internet. It allows users to rent virtual machines, storage, and networking resources on-demand, without the need for physical hardware. Azure Virtual Machines is a prime example of an IaaS offering, where users can deploy and manage VMs inside an Azure virtual network.
* **On-premises hosting** involves deploying and managing applications on local servers within an organization's own data center. This option provides the highest level of control over the infrastructure but requires significant investment in hardware, maintenance, and IT staff. Azure also supports hybrid cloud solutions, allowing integration between on-premises infrastructure and Azure services.

Tip

You can extend your study of Azure AI-ready compute solutions with the [Describe Azure compute and networking services](/en-us/training/modules/describe-azure-compute-networking-services/) module.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (3/11): Design for Azure Virtual Machines solutions

[Read in English](#)

# Design for Azure Virtual Machines solutions

[Azure Virtual Machines](/en-us/azure/virtual-machines/) is the basis of the Azure Infrastructure-as-a-Service (IaaS) model. Virtual Machines can be used for developing, testing, and deploying applications in the cloud, or to extend your datacenter. Virtual Machines offers a fast, scalable, flexible way to add more compute power to your enterprise.

### Things to know about Azure Virtual Machines

There are two main scenarios where Azure Virtual Machines can be an ideal compute solution for an infrastructure. Virtual Machines can be used to build new workloads and migrate data by using the lift and shift pattern.

![Flowchart that shows the decision tree for selecting Azure Virtual Machines to build new workloads and to support lift and shift migration.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-virtual-machines.png)

* **Build new workloads**: Azure Virtual Machines is ideal when you're building new workloads and demand for your applications can fluctuate. It's economical to run your applications on a virtual machine in Azure.
* **Lift and shift migration**: If you're using lift and shift (rehosting) migration to move data and applications from an on-premises location, targeting Azure Virtual Machines in the cloud is an effective strategy.

### Things to consider when using Azure Virtual Machines

Let's walk through a checklist of things to consider when using Azure Virtual Machines as a compute solution. As you review these points, think about what configuration is needed for the Tailwind Traders requirements.

* Start with your network.
* Name your virtual machine, and decide the location.
* Determine the size of your virtual machine.
* Review the pricing model, and Azure Storage options.
* Select an operating system.

#### Network configuration

The first thing to think about isn't your virtual machines at all - it's the network. Spend some time thinking about your network configuration for Tailwind Traders. Network addresses and subnets aren't trivial to change after they're configured. If you have an on-premises network, you want to carefully consider the network topology before you create any virtual machines.

#### Virtual machine name

Some developers don't give much thought about the name for a virtual machine. However, the **virtual machine name** defines a manageable **Azure resource**, and the value isn't easy to change. Choose machine names that are meaningful and consistent, so you can easily identify what each virtual machine does.

#### Virtual machine location

Azure has datacenters all over the world filled with servers and disks. These datacenters are grouped into geographic regions like West US, North Europe, Southeast Asia, and so on. The datacenters provide redundancy and availability.

Each virtual machine is in a region where you want the resources like CPU and storage to be allocated. The regional location lets you place your virtual machines as close as possible to your users. The location of the machine can improve performance and ensure you meet any legal, compliance, or tax requirements.

There are two other points to consider about the virtual machine location.

* The machine location can limit your available options. Each region has different hardware available, and some configurations aren't available in all regions.
* There are price differences between locations. To find the most cost-effective choice, check for your required configuration in different regions.

#### Virtual machine size

After you choose the virtual machine name and location, you need to decide on the size of your machine. Azure offers different memory and storage options for different [virtual machine sizes](/en-us/azure/virtual-machines/sizes).

The best way to determine the appropriate machine size is to consider the type of workload your machine needs to run. Based on the workload, you can choose from a subset of available virtual machine sizes. The following table shows size classifications for Azure Virtual Machines workloads and recommended usage scenarios.

| **Classification** | **Description** | **Scenarios** |
| --- | --- | --- |
| **General purpose** | General-purpose virtual machines are designed to have a balanced CPU-to-memory ratio. | - Testing and development   - Small to medium databases   - Low to medium traffic web servers |
| **Compute optimized** | Compute optimized virtual machines are designed to have a high CPU-to-memory ratio. | - Medium traffic web servers   - Network appliances   - Batch processes   - Application servers |
| **Memory optimized** | Memory optimized virtual machines are designed to have a high memory-to-CPU ratio. | - Relational database servers   - Medium to large caches   - In-memory analytics |
| **Storage optimized** | Storage optimized virtual machines are designed to have high disk throughput and I/O. | - Virtual machines running databases |
| **GPU** | GPU virtual machines are specialized virtual machines targeted for heavy graphics rendering and video editing. | - Model training and inferencing with deep learning |
| **High performance computes** | High performance compute offers the fastest and most powerful CPU virtual machines with optional high-throughput network interfaces. | - Workloads that require fast performance   - High traffic networks |

#### Virtual machine pricing

A subscription is billed two separate costs for every virtual machine: *compute* and *storage*. By separating these costs, you can scale them independently and only pay for what you need.

* **Compute costs**: Compute expenses are priced on a per-hour basis but billed on a per-minute basis. If the virtual machine is deployed for 55 minutes, you're charged for only 55 minutes of usage. You're not charged for compute capacity if you stop and deallocate the virtual machine. The [hourly price](https://azure.microsoft.com/pricing/details/virtual-machines/linux/) varies based on the virtual machine size and operating system you select.
* **Storage costs**: You're charged separately for the Azure Storage the virtual machine uses. The status of the virtual machine has no relation to the Azure Storage charges that are incurred. You're always charged for any Azure Storage used by the disks.

#### Azure Storage

[Azure Managed Disks](/en-us/azure/virtual-machines/managed-disks-overview) handle Azure storage account creation and management in the background for you. You specify the disk size and the performance tier (Standard or Premium). Azure creates and manages the disk. As you add disks or scale the virtual machine up and down, you don't have to worry about the storage being used.

#### Operating system

Azure provides various operating system images that you can install into the virtual machine, including several versions of Windows and flavors of Linux. Azure bundles the cost of the operating system license into the price.

* If you're looking for more than just base operating system images, you can search [Azure Marketplace](https://azuremarketplace.microsoft.com/marketplace/apps/category/compute). There are various install images that include not only the operating system but popular software tools, such as WordPress. The image stack consists of a Linux server, Apache web server, a MySQL database, and PHP. Instead of setting up and configuring each component, you can install an Azure Marketplace image and get the entire stack all at once.
* If you don't find a suitable operating system image, you can create your own disk image. Your disk image can be uploaded to Azure Storage and used to create an Azure virtual machine. Keep in mind that Azure only supports 64-bit operating systems.

#### Business application

Try the [Azure Virtual Machines selector tool](https://azure.microsoft.com/pricing/vm-selector/) to find other sizes that best fit your workload.

Tip

Learn more about virtual machines with the [Introduction to Azure virtual machines](/en-us/training/modules/intro-to-azure-virtual-machines/) module.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (4/11): Design for Azure Batch solutions

[Read in English](#)

# Design for Azure Batch solutions

[Azure Batch](/en-us/azure/batch/batch-technical-overview) runs large-scale applications efficiently in the cloud. You can schedule compute-intensive tasks and dynamically adjust resources for your solution without managing infrastructure. Azure Batch can create and manage a pool of compute nodes (virtual machines). Azure Batch can also install the application you want to run, and schedule jobs to run on the compute nodes.

### Things to know about Azure Batch

There are many scenarios where Azure Batch can be an ideal compute solution for your infrastructure. Azure Batch is similar to Azure Virtual Machines and can be used to build new workloads and migrate data.

![Flowchart that shows the decision tree for selecting Azure Batch to build new workloads, and to support lift and shift or cloud-optimized migrations.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-azure-batch.png)

* Azure Batch works well with applications that run independently (parallel workloads).
* Azure Batch is effective for applications that need to communicate with each other (tightly coupled workloads). You can use Batch to build a service that runs a Monte Carlo simulation for a financial services company or a service to process images.
* Azure Batch enables large-scale parallel and high-performance computing (HPC) batch jobs with the ability to scale to tens, hundreds, or thousands of virtual machines. When you're ready to run a job, Azure Batch:

  + Starts a pool of compute virtual machines for you.
  + Installs applications and staging data.
  + Runs jobs with as many tasks as you have.
  + Identifies failures, requeues work, and scales down the pool as work completes.

#### How Azure Batch works

A typical real-world scenario for Azure Batch requires data and application files. The Batch workflow begins with uploading the data and application files to an Azure storage account. Based on the demand, you create a Batch pool with as many Windows or Linux virtual compute nodes as needed. If the demand increases, compute nodes can be automatically scaled.

![Diagram that shows how Azure Batch works to upload, download, create, and monitor tasks.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/azure-batch.png)

As you plan for your own configuration, you can separate aspects of the scenario into two parts: your service and the Azure Batch compute.

* **Your service** uses Azure as the platform. The platform is used for completing computationally intensive work and retrieving results. You can also monitor jobs and task progress.
* **Azure Batch operates as the compute platform behind your service**. Batch uses Azure Storage to fetch applications or data needed to complete a task. Azure Batch writes output to Azure Storage. Behind the scenes, there are collections (pools) of virtual machines. Pools are the resources that jobs and tasks are executed on.

### Things to consider when using Azure Batch

Let's look at some best practices for using Azure Batch. As you review the suggestions, think about what scenarios can be accomplished by integrating Azure Batch in the Tailwind Traders infrastructure.

* **Consider pools**. If your jobs consist of short-running tasks, don't create a new pool for each job. The overhead to create new pools diminishes the run time of the job. Also, it's best to have your jobs use pools dynamically. If your jobs use the same pool for everything, there's a higher chance of failure.
* **Consider nodes**. Individual nodes aren't guaranteed to always be available. If your Azure Batch workload requires deterministic, guaranteed progress, you should allocate pools with multiple nodes. Consider using isolated virtual machine sizes for workloads with compliance or regulatory requirements.
* **Consider jobs**. Uniquely name your jobs so you can accurately monitor and log the activity. Consider grouping your tasks into efficiently sized jobs. It's more efficient to use a single job that contains 1,000 tasks rather than creating 100 jobs that have 10 tasks each.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (5/11): Design for Azure App Service solutions

[Read in English](#)

# Design for Azure App Service solutions

[Azure App Service](/en-us/azure/app-service/overview) is an HTTP-based service that lets you build and host web apps, background jobs, mobile backends, and RESTful APIs. You can use the programming language of your choice and build automated deployments from GitHub, Azure Pipelines, or any Git repo. App Service offers automatic scaling and high availability.

### Things to know about Azure App Service

With Azure App Service, all your apps share [common benefits](/en-us/azure/app-service/overview). These benefits make App Service the ideal compute solution for any hosted web application to support new workloads and migrate data.

![Flowchart that shows the decision tree for selecting Azure App Service to build new workloads and to support lift and shift migrations.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-azure-app-service.png)

* Azure App Service is a platform as a service (PaaS) environment. You focus on the website development and API logic. Azure handles the infrastructure to run and scale your web apps.
* App Service supports development in multiple languages and frameworks, and offers integrated deployment and management with secured endpoints.
* App Service offers built-in load balancing and traffic management at global scale with high availability.
* App Service provides [built-in authentication and authorization capabilities](/en-us/azure/app-service/overview-authentication-authorization) (sometimes referred to as *Easy Auth*). You can sign in users and access data by writing minimal or no code.

#### Continuous deployment

Azure App Service enables continuous deployment. [Azure DevOps Services](/en-us/azure/devops/user-guide/what-is-azure-devops) provides developer services for support teams to plan work, collaborate on code development, and build and deploy applications. Whenever possible when continuously deploying your code, use [deployment slots](/en-us/azure/app-service/deploy-staging-slots) for a new production build.

![Diagram that shows container slots for development, staging, primary, and production when using Azure App Service.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/container-slots.png)

When you choose a Standard App Service Plan tier or better, you can deploy your app to a staging environment, validate your changes, and do performance tests. When you're ready, you can swap your staging and production slots. The swap operation triggers the necessary worker instances to match your production scale.

#### Azure App Service costs

You pay for the Azure compute resources your app uses while it processes requests. The cost is based on the [Azure App Service plan](/en-us/azure/app-service/overview-hosting-plans) you choose. The App Service plan determines how much hardware is devoted to your host. The plan specifies whether you're using dedicated or shared hardware and how much memory is reserved. You can have different app service plans for different apps, and your plan can be scaled up and down at any time.

### Things to consider when using Azure App Service

Let's look at some scenarios for using Azure App Service. As you review these options, think about how you can integrate Azure App Service in the Tailwind Traders infrastructure.

* **Consider web apps**. Create web apps with App Service by using ASP.NET, ASP.NET Core, Java, Ruby, Node.js, PHP, or Python. You can choose either Windows or Linux as the host operating system.
* **Consider API apps**. Build API apps similar to REST-based web APIs with your choice of language and framework. Azure App Service offers full Swagger support, and the ability to package and publish your API in Azure Marketplace. The apps can be consumed from any HTTP or HTTPS client.
* **Consider WebJobs**. Use the App Service [WebJobs](/en-us/azure/app-service/webjobs-create) feature to run a program or script. Program examples include Java, PHP, Python, or Node.js. Script examples include cmd, bat, PowerShell, or Bash. WebJobs are scheduled or run with a trigger. WebJobs are often used to run background tasks as part of your application logic.
* **Consider Mobile apps**. Exercise the Mobile Apps feature of Azure App Service to quickly build a backend for iOS and Android apps. On the mobile app side, App Service provides SDK support for native iOS and Android, Xamarin, and React native apps. With just a few steps in the Azure portal, you can:

  + Store mobile app data in a cloud-based SQL database.
  + Authenticate customers against common social providers, such as MSA, Google, X, and Facebook.
  + Send push notifications.
  + Execute custom back-end logic in C# or Node.js.
* **Consider continuous deployment**. Choose the Standard App Service Plan tier or better to enable continuous deployment of your code. Deploy your app to a staging slot and validate your app with test runs. When the app is ready for release, swap your staging and production slots. The swap operation warms up the necessary worker instances to match your production scale, which eliminates downtime.
* **Consider authentication and authorization**. Take advantage of the built-in authentication capabilities in Azure App Service. You don't need any language, SDK, security expertise, or even any code to use the functionality in your web app or API. You can integrate with multiple sign-in providers, such as Microsoft Entra ID, Facebook, Google, and X. Azure Functions offers the same built-in authentication features that are available in App Service.
* **Consider multiple plans to reduce costs**. Configure different Azure App Service plans for different apps. Scale your plan up and down at any time. Start testing your web app in a Free App Service plan and pay nothing. When you want to add your custom DNS name to the web app, just scale your plan up to the Shared tier.

Tip

Continue your learning with the [Configure Azure App Service](/en-us/training/modules/configure-azure-app-services/) module.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (6/11): Design for Azure Container Instances solutions

[Read in English](#)

# Design for Azure Container Instances solutions

Virtual machines are an excellent way to reduce costs versus the investments that are necessary for physical hardware. However, each virtual machine is still limited to a single operating system. If you want to run multiple instances of an application on a single host machine, containers are an excellent choice.

This video highlights the differences between virtual machines and containers.

### Things to know about Azure Container Instances

[Azure Container Instances](/en-us/azure/container-instances/container-instances-overview) are a fast and simple way to run a container on Azure. Scenarios for using Azure Container Instance include simple applications, task automation, and build jobs.

Azure Container Instances offers many benefits, including fast startup, per second billing, and persistent storage. These benefits make Azure Container Instances a great compute solution to support new workloads and migrate data by using the lift and shift pattern.

![Flowchart that shows the decision tree for selecting Azure Container Instances to build new workloads and to support lift and shift migrations.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-azure-container-instances.png)

* Azure Container Instances enables fast startup. You can launch containers in seconds for immediate access to applications.
* Azure Container Instances implements per second billing. You incur costs only while your container is running.
* Azure Container Instances supports custom sizes for your containers. You can specify exact values for CPU cores and memory and avoid costs for unused resources.
* Container Instances offers persistent storage. Azure Files shares can be mounted directly to a container to retrieve and persist state.
* Container Instances can be used with Linux and Windows. Schedule both Windows and Linux containers using the same API.

#### Container groups

The top-level resource in Azure Container Instances is the *container group*. A container group is a collection of containers that get scheduled on the same host machine. The containers in a group share a lifecycle, resources, local network, and storage volumes.

![Diagram that shows container groups with access from DNS on port 80 and Azure files on port 1433.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/container-groups.png)

Multi-container groups are useful when you want to divide a single functional task into several container images. Different teams use these images. Some example scenarios include:

* A container serving a web application and a container pulling the latest content from source control.
* An application container and a logging container. The logging container collects the logs and metrics output by the main application and writes them to long-term storage.
* An application container and a monitoring container. The monitoring container periodically makes a request to the application to ensure it's running and responding correctly, and raises alerts as needed.
* A front-end container and a back-end container. The frontend might serve a web application with the backend running a service to retrieve data.

### Things to consider when using Azure Container Instances

When you work with Azure Container Instances, there are several recommended security practices.

* **Use a private registry**. Containers are built from images that are stored in one or more repositories. These repositories can belong to a public registry or to a private registry. An example of a private registry is the [Docker Trusted Registry](https://docs.docker.com/datacenter/dtr/), which can be installed on-premises or in a virtual private cloud. Another example is [Azure Container Registry](/en-us/azure/container-registry/) that can be used to build, store, and manage container images and artifacts.
* **Ensure image integrity throughout the lifecycle**. Part of managing security throughout the container lifecycle is to ensure the integrity of the container images. Images with vulnerabilities, even minor, shouldn't be allowed to run in a production environment. Keep the number of production images small to ensure they can be managed effectively.
* **Monitor container resource activity**. Monitor your resource activity, like files, network, and other resources that your containers access. Monitoring resource activity and consumption are useful both for performance monitoring and as a security measure.

Tip

Learn more about container instances in the [Configure Container Instance](/en-us/training/modules/configure-azure-container-instances/) module.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (7/11): Design for Azure Kubernetes Service solutions

[Read in English](#)

# Design for Azure Kubernetes Service solutions

[Kubernetes](https://azure.microsoft.com/topic/what-is-kubernetes/) is a portable, extensible open-source platform for automating deployment, scaling, and the management of containerized workloads. This orchestration platform provides the same ease of use and flexibility as with Platform as a Service (PaaS) and Infrastructure as a Service (IaaS) offerings. Kubernetes provides both *container management* and *container orchestration*.

![Diagram that shows how container orchestration dynamically or automatically scales container instances.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/container-scaling.png)

Container management is the process of organizing, adding, removing, or updating a significant number of containers. Most of these tasks are manual and error prone. Container orchestration is a system that automatically deploys and manages containerized applications. The orchestrator can dynamically increase or decrease the deployed instances of the managed application. The orchestrator can also ensure all deployed container instances get updated if a new version of a service is released.

[Azure Kubernetes Service (AKS)](/en-us/azure/aks/intro-kubernetes) manages your hosted Kubernetes environment and makes it simple to deploy and manage containerized applications in Azure.

### Things to know about Azure Kubernetes Service

The Azure Kubernetes Service environment is enabled with many features, such as automated updates, self-healing, and easy scaling. Review the following characteristics that make AKS an appealing compute option to build new workloads and support lift and shift migrations.

![Flowchart that shows the decision tree for selecting Azure Kubernetes Service to build new workloads and to support lift and shift migrations.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-azure-kubernetes-service.png)

* Azure manages the Kubernetes cluster for free. You manage the agent nodes in the cluster and only pay for the virtual machines on which your nodes run.
* When you create the cluster, you can use Azure Resource Manager (ARM) templates to automate cluster creation. With ARM templates, you specify features like as advanced networking, Microsoft Entra ID integration, and monitoring.
* AKS gives you the benefits of open-source Kubernetes. You don't have the complexity or operational overhead of running your own custom Kubernetes cluster.

### Things to consider when using Azure Kubernetes Service

There are several factors to consider when deciding whether Azure Kubernetes Service is the right compute solution for your infrastructure. A good approach is to plan your strategy from two points of view. Consider the features from the approach of a *green field* new project, and also from the perspective of a *lift-and-shift* migration. The following features are configurable when you create a new cluster and also after you deploy.

| Feature | Consideration | Solution |
| --- | --- | --- |
| **Identity and security management** | *Do you already use existing Azure resources and make use of Microsoft Entra ID?* | You can configure an Azure Kubernetes Service cluster to integrate with Microsoft Entra ID and reuse existing identities and group membership. |
| **Integrated logging and monitoring** | *Are you using Azure Monitor?* | Azure Monitor provides performance visibility of the cluster. |
| **Automatic cluster node and pod scaling** | *Do you need to scale up or down a large containerization environment?* | AKS supports two auto cluster scaling options. The *horizontal pod autoscaler* watches the resource demand of pods and increases pods to meet demand. The *cluster autoscaler* component watches for pods that can't be scheduled because of node constraints. It automatically scales cluster nodes to deploy scheduled pods. |
| **Cluster node upgrades** | *Do you want to reduce the number of cluster management tasks?* | AKS manages Kubernetes software upgrades and the process of cordoning off nodes and draining them. |
| **Storage volume support** | *Does your application require persisted storage?* | AKS supports both static and dynamic storage volumes. Pods can attach and reattach to these storage volumes as they're created or rescheduled on different nodes. |
| **Virtual network support** | *Do you need pod-to-pod network communication or access to on-premises networks from your AKS cluster?* | An AKS cluster can be deployed into an existing virtual network with ease. |
| **Ingress with HTTP application routing support** | *Do you need to make your deployed applications publicly available?* | The HTTP application routing add-on makes it easy to access AKS cluster deployed applications. |
| **Docker image support** | *Do you already use Docker images for your containers?* | By default, AKS supports the Docker file image format. |
| **Private container registry** | *Do you need a private container registry?* | AKS integrates with Azure Container Registry (ACR). You aren't limited to ACR though, you can use other container repositories, public, or private. |

#### Business application

Take a few minutes to read about how [Mercedes-Benz R&D is using Azure Kubernetes Service](https://customers.microsoft.com/story/784791-mercedes-benz-r-and-d-creates-container-driven-cars-powered-by-microsoft-azure).

Tip

Learn more about Kubernetes in the [Introduction to Kubernetes Service](/en-us/training/modules/intro-to-azure-kubernetes-service/) module.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (8/11): Design for Azure Functions solutions

[Read in English](#)

# Design for Azure Functions solutions

[Azure Functions](/en-us/azure/azure-functions/functions-overview) is a serverless application platform. Functions are used when you want to run a small piece of code in the cloud, without worrying about the infrastructure.

### Things to know about Azure Functions

Let's review some benefits and scenarios of Azure Functions that make it a great compute solution for building new workloads.

![Flowchart for selecting Azure Functions solutions to build new workloads.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-azure-functions.png)

* Azure Functions provides intrinsic scalability. You're charged only for the resources you use.
* With Azure Functions, you can write your function code in the language of your choice.
* Azure Functions supports *compute on demand* in two significant ways:

  + Azure Functions lets you implement your system's logic into readily available blocks of code. These code blocks (functions) can run anytime you need to respond to critical events.
  + As requests increase, Azure Functions meets the demand with as many resources and function instances as necessary. As requests complete, any extra resources and application instances drop off automatically.
* Azure Functions is an ideal solution for handling specific definable actions triggered by an event. A function can process an API call and store the processed data in Azure Cosmos DB. After the data transfer happens, another function can trigger a notification.

  ![Diagram that shows how Azure Functions responds to API calls and outputs data to Azure Notification Hubs.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/azure-functions-events.png)

### Things to consider when using Azure Functions

Let's look at some best practices for using Azure Functions. As you consider these suggestions, think about the advantages to using Azure Functions in the Tailwind Traders infrastructure.

* **Consider long running functions**. Avoid large, long-running functions that can cause unexpected time out issues. Whenever possible, refactor large functions into smaller function sets that work together and return responses faster. The default time out is 300 seconds for Consumption Plan functions, and 30 minutes for any other plan.
* **Consider durable functions**. Overcome time out issues in your configuration with durable functions and smaller function sets. [Durable functions](/en-us/azure/azure-functions/durable/durable-functions-overview?tabs=csharp) let you write stateful functions. Behind the scenes, the function manages the application state, checkpoints, and restarts. An example application pattern for durable functions is *function chaining*. Function chaining executes a sequence of functions in a specific order. The output of one function is applied to the input of another function.
* **Consider performance and scaling**. Plan how to group functions with different load profiles. Consider a scenario where you have two functions. One function processes many thousands of queued messages and has low memory requirements. The other function is called only occasionally but has high memory requirements. In this scenario, you might want to deploy separate function applications, where each function has its own set of resources. Separate resources means you can independently scale the functions.
* **Consider defensive functions**. Design your functions for exceptions. Downstream services, network outages, or memory limits can cause a function to fail. Write your functions so they can continue if a failure occurs.
* **Consider not sharing storage accounts**. Maximize performance by using a separate storage account for each function application. When you create a function app, associate it with a unique storage account. Using a unique storage account is important if your function generates a high volume of storage transactions.

#### Business application

Take a few minutes to read about other [Azure Functions best practices](/en-us/azure/azure-functions/functions-best-practices).

Tip

Learn more about Azure Functions in the [Explore Azure Functions](/en-us/training/modules/explore-azure-functions/) module.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (9/11): Design for Azure Logic Apps solutions

[Read in English](#)

# Design for Azure Logic Apps solutions

[Azure Logic Apps](https://azure.microsoft.com/services/logic-apps) is another type of serverless compute solution that offers a cloud-based platform for creating and running automated *workflows*. Workflows are step-by-step processes that integrate your applications, data, services, and systems. With Azure Logic Apps, you can quickly develop highly scalable integration solutions for your enterprise and business-to-business (B2B) scenarios.

### Things to know about Azure Logic Apps

Let's review some characteristics of Azure Logic Apps and scenarios for using the compute solution to build new workloads.

![Flowchart for selecting Azure Logic Apps solutions to build new workloads.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-azure-logic-apps.png)

* Azure Logic Apps is a component of [Azure Integration Services](https://azure.microsoft.com/product-categories/integration/). Logic Apps simplifies the way you connect legacy, modern, and cutting-edge systems across cloud, on-premises, and hybrid environments.
* With Logic Apps, you can schedule and send email notifications by using Office 365 when a specific event happens, such as a new file uploaded.
* Use Logic Apps to route and process customer orders across on-premises systems and cloud services.
* Implement Logic Apps to move uploaded files from an SFTP or FTP server to Azure Storage.
* Monitor tweets and analyze sentiment with Logic Apps, and create alerts or tasks for items that need review.

#### Compare Azure Logic Apps and Azure Functions

Azure Logic Apps is similar to Azure Functions as a compute service, but there are basic differences. Azure Functions is a **code-first** technology that uses durable functions. Azure Logic Apps is a **design-first** technology. Review the following flowchart and table to compare the two solutions.

![Flowchart that shows the decision tree for when to use Azure Functions and Azure Logic Apps.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/select-logic-apps.png)

| Compare | Azure Functions | Azure Logic Apps |
| --- | --- | --- |
| **Development** | Code-first | Design-first |
| **Method** | Write code and use the durable functions extension | Create orchestrations with a GUI or by editing configuration files |
| **Connectivity** | - [Large selection of built-in binding types](/en-us/azure/azure-functions/functions-triggers-bindings)   - Write code for custom bindings | - [Large collection of connectors](/en-us/azure/connectors/apis-list)   - [Enterprise Integration Pack for B2B scenarios](/en-us/azure/logic-apps/logic-apps-enterprise-integration-overview)   - [Build custom connectors](/en-us/azure/logic-apps/custom-connector-overview) |
| **Monitoring** | Azure Application Insights | Azure portal, Azure Monitor Logs (Log Analytics) |

### Things to consider when using Azure Logic Apps

There are several points to consider when deciding whether Azure Logic Apps is the ideal compute solution for your infrastructure. Review the following considerations, and think about how Azure Logic Apps can enhance the compute strategy for Tailwind Traders.

* **Consider integration**. Use Logic Apps to provide the critical infrastructure component of integration with services. Logic Apps is a good option when you need to get multiple applications and systems to work together. If you're building an app with no external connections, Logic Apps is probably not the best option.
* **Consider performance**. Scale your apps automatically with the Logic Apps execution engine. Logic Apps can process large datasets in parallel to let you achieve high throughput. However, fast activation time isn't always guaranteed, nor enforcement of real-time constraints on execution time.
* **Consider conditional expressions**. Build highly complex and deeply nested conditionals into your Logic Apps. Logic Apps provides control constructs like Boolean expressions, switch statements, and loops so your apps can make decisions based on your data.
* **Consider connectors**. Investigate whether prebuilt connectors are available for all the services you need to access. You might need to create custom connectors. If a service has an existing REST or SOAP API, you can make the custom connector in a few hours without writing any code. Otherwise, you need to create the API first before making the connector.
* **Consider mixing compute solutions**. Take advantage of diverse features by mixing and matching services when you build an orchestration. You can call functions from Logic Apps, and call logic apps from an Azure function. Build each orchestration based on the service capabilities or your personal preference.
* **Consider other options**. Know when *not* to use Azure Logic Apps. There are cases where Logic Apps might not be the best option. Logic Apps isn't an ideal solution for real-time requirements, complex business rules, or if you're using nonstandard services.

#### Business application

This flowchart shows a detailed decision tree for when to use Azure Logic Apps.

[![Flowchart that shows a detailed decision tree for when to use Azure Logic Apps.](https://learn.microsoft.com/en-us/training/wwl-azure/design-compute-solution/media/investigate-logic-apps-thumbnail.png)](../../wwl-azure/design-compute-solution/media/investigate-logic-apps.png#lightbox)

Tip

Continue learning about Azure Logic Apps in the [Introduction to Azure Logic Apps](/en-us/training/modules/intro-to-logic-apps/) module.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (10/11): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders has several active development projects. As the solution Architect for the company, you're responsible for selecting the right compute technology for each project. Ideally, you'd like to create compute resources and configure them to do the work and only pay for the services used.

Here are the specific project requirements:

* **Real-time inventory tracking.** Each evening, product availability is updated on the company website. The management team wants the stock inventory updated as soon as products are ordered. To fulfill this requirement, the product database needs to be updated, and stock reorder notifications need to be sent, as needed. The current program is a Windows service written in C#.
* **Migrate datacenter virtual machines**. The datacenter virtual machines host relational database servers. These machines are used for online orders. The company needs a solution to move this capability to the cloud.
* **Host data processing application in the cloud.** The company has a small data processing application. The app ingests new product photos and writes the content to Azure Blob Storage. The app takes only a few seconds to run. The sales team needs a solution that hosts the app in the cloud and reduces costs.

### Answer the following questions

Choose the best response for each question.

1.

Which compute option best supports the real-time inventory tracking requirement?

Azure Logic Apps

Azure Functions

Azure Virtual Machines

2.

What type of virtual machine is best for the datacenter migration requirement?

General purpose VM

Compute-optimized VM

Memory-optimized VM

3.

What compute solution is best for hosting the company's data processing application?

Azure Container Instances

Azure Virtual Machines

Web Apps (supported by Azure App Service)

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (1/4): Design an Azure compute solution

### Unit (11/11): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to choose and recommend an Azure compute solution. You reviewed scenarios for Azure Virtual Machines, Azure Logic Apps, Azure Functions, and Azure Container Instances. Azure Logic Apps and Azure Functions offer serverless compute options. You also looked at scenarios for supporting applications with Azure Batch, Azure App Service, and Azure Kubernetes Service. App Service lets you use the programming language of your choice. Azure Kubernetes Service makes it simple to deploy and manage containerized applications. You explored how to host applications in the cloud with Azure compute services to improve performance, scalability, and flexibility.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* Compare and contrast how Azure virtual machines are different from Azure containers. Illustrate through examples when to select each product.
* How can I simplify managing Azure containers? What orchestration products are available in Azure? Create a table of pros and cons.
* What Azure products are available to host a website? Rank the solutions based on ease of use.
* What is the difference between Azure Functions and Azure Logic Apps? Provide examples when to use each product.

## Learn more with Azure documentation

* Choose an [Azure compute service](/en-us/azure/architecture/guide/technology-choices/compute-decision-tree).
* Review [documentation for virtual machines in Azure](/en-us/azure/virtual-machines/).
* Read about [Azure App Service](/en-us/azure/app-service/overview).
* Read about [Azure Batch](/en-us/azure/batch/batch-technical-overview).
* Read about [Azure Container Instances](/en-us/azure/container-instances/container-instances-overview).
* Read about [Azure Functions](/en-us/azure/azure-functions/functions-overview).
* Read about [Azure Logic Apps](https://azure.microsoft.com/services/logic-apps/).
* Discover [what is Kubernetes](https://azure.microsoft.com/topic/what-is-kubernetes/).
* Read about the [Azure Kubernetes Service](/en-us/azure/aks/intro-kubernetes).
* Review [security considerations for Azure Container Instances](/en-us/azure/container-instances/container-instances-image-security).

## Learn more with self-paced training

* Complete the [Describe Azure compute and networking services](/en-us/training/modules/describe-azure-compute-networking-services/) module.
* Complete the [Introduction to Azure virtual machines](/en-us/training/modules/intro-to-azure-virtual-machines/) module.
* Complete the [Configure Azure App Service](/en-us/training/modules/configure-azure-app-services/) module.
* Complete the [Configure Container Instance](/en-us/training/modules/configure-azure-container-instances/) module.
* Complete the [Introduction to Azure Kubernetes Service](/en-us/training/modules/intro-to-azure-kubernetes-service/).
* Complete the [Explore Azure Functions](/en-us/training/modules/explore-azure-functions/) module.
* Complete the [introduction to Azure Logic Apps](/en-us/training/modules/intro-to-logic-apps/) module.

---


## Module (2/4): Design an application architecture

> **Context**: Module (2/4): Design an application architecture

### Unit (1/11): Introduction

[Read in English](#)

# Introduction

The cloud is changing how applications are designed and secured. Instead of monoliths, applications are divided into smaller, decentralized services. These services communicate through APIs or by using asynchronous messaging or events. The services scale horizontally, adding new instances as demand requires.

These design changes bring new challenges. Application states are distributed, and operations are done in parallel and asynchronously. Applications must:

* Communicate with each other effectively.
* Be able to be deployed rapidly.
* Be resilient when failures occur.
* Be able to integrate with other systems seamlessly.

In this module, we explore how Azure lets you create AI-ready applications composed of various components, including website front ends, back-end services, and triggered functions. We investigate how Azure includes various communication strategies to enable the components to pass data to each other.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. The company operates retail hardware stores across the globe and online.

As you work through this module, suppose you work for Tailwind Traders. You're tasked with evaluating and designing an effective application architecture for the company. The architecture should provide the best Azure solutions for exchanging messages. The strategy must help automate deployment solutions for the company applications, respond appropriately to events, and manage configurations. You're researching how Azure enables integration with APIs and provides appropriate caching.

## Learning objectives

In this module, you learn how to:

* Describe message and event scenarios.
* Design a messaging solution.
* Design an Azure Event Hubs messaging solution.
* Design an event-driven solution.
* Design an automated app deployment solution.
* Design an API integration solution.
* Design an application configuration management solution.
* Design a caching solution.

## Skills measured

The content in the module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design infrastructure solutions

* Design an application architecture

  + Recommend a messaging architecture.
  + Recommend an event-driven architecture.
  + Recommend a solution for API integration.
  + Recommend a caching solution for applications.
  + Recommend an application configuration management solution.
  + Recommend an automated deployment solution for applications.

## Prerequisites

* Working experience with developing cloud applications.
* Conceptual knowledge of messaging, events, code deployments, configurations, API management, and app caching.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (2/11): Describe message and event scenarios

[Read in English](#)

# Describe message and event scenarios

Your first decision in your AI-ready application architecture design is to plan how the application components communicate. Defining your component strategy helps you choose the appropriate Azure service.

Suppose you're designing the architecture for a home improvement video-sharing application for Tailwind Traders. You want your application to be as reliable and scalable as possible. You're planning to use Azure technologies to build a robust communication infrastructure. Before you can choose the appropriate Azure services, you need to design how each application component communicates with the other components. For each type of communication, you might choose a different Azure technology.

### Things to know about messages and events

Most application components communicate by sending messages or events. Azure offers various services to support the different communication strategies.

#### Messages

Let's examine the characteristics of [messages](/en-us/azure/event-grid/compare-messaging-services#message).

* Messages contain raw data produced by one component and consumed by another component.
* A message contains the data itself, not just a reference to that data.

In a message communication, the sending component expects the destination to process the data in a certain way. The integrity of the overall system might depend on both the sender and receiver doing a specific job.

Suppose a user uploads a new video by using your mobile video-sharing app. Your mobile app must send the video to the web API that runs in Azure. The video file must be sent, not just an alert that indicates there's a new video. The mobile app expects that the web API stores the new video in the database and makes the video available to other users.

#### Events

Now let's take a closer look at [events](/en-us/azure/event-grid/compare-messaging-services#event).

Events are lighter weight than messages and are most often used for broadcast communications. An event-driven architecture consists of event producers that generate a stream of events, event consumers that listen for these events, and event channels that transfer events from producers to consumers.

![Diagram of an event with producers and subscribers.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/event-pull.png)

With events, receiving components generally decide the communications in which they're interested and then subscribe to those events. An intermediary manages the subscription process. The intermediary uses services like Azure Event Grid or Azure Event Hubs. When publishers send an event, the intermediary routes that event to any interested parties. This pattern is known as a *publish-subscribe* architecture and is the most used.

Events have the following characteristics:

* An event is a lightweight notification that indicates something occurred.
* An event can be sent to multiple receivers or to none.
* An event publisher has no expectations about actions by a receiving component.
* An event is often intended to "fan out" or have many subscribers for each publisher.
* An event is a discrete unit that's unrelated to other events, but an event might be part of a related and ordered series.

### Things to consider when choosing messages or events

Review the following scenarios regarding when to choose message or event communication for your application architecture for Tailwind Traders.

* **Consider messages and events**. It's not uncommon for an application to implement both events and messages. An app can use events for some components and functions and messages for other components. Choose each Azure service to meet the specific needs of each component of your app.
* **Consider sender expectations**. If the sending component in your application expects the destination to process the component in a specific way, consider implementing messages. If the sender component in your application has no requirements for the destination component, you might implement events rather than messages.
* **Consider guaranteed communication**. If you're building a distributed application and want to guarantee all communication is processed, consider using messages. In a message communication, there's an expectation that both the message sender and receiver complete their tasks.
* **Consider ephemeral communication**. Ephemeral means the communication is dropped if there are no subscribing receivers. If your application doesn't require subscribers or actions from any receiver, consider using events.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (3/11): Design a messaging solution

[Read in English](#)

# Design a messaging solution

Azure offers two message-based solutions, Azure Queue Storage and Azure Service Bus. Queue Storage stores large numbers of messages in Azure Storage. Service Bus is a message broker that decouples applications and services. We examine the different features and capabilities of these services and consider how to choose which service to implement.

One of your design tasks for Tailwind Traders is to recommend a design for their product demo application. Customers use the app to get the latest tips, reviews, and instructions for featured home improvement products. You have two requirements for the app design:

* Ensure all content files are uploaded to the web API reliably from the mobile app. Files include text, images, and video.
* Deliver details about new files directly to the app, such as when a customer posts a new product review or a video is added.

For these app requirements, the ideal solution is a message-based system. This video from the Developer course explains the different message queue solutions.

### Things to know about Azure Queue Storage

[Azure Queue Storage](/en-us/azure/storage/queues/storage-queues-introduction) is a service that uses Azure Storage to store large numbers of messages. Examine the following characteristics of the service.

![Illustration of a storage account with two message queues in Azure Queue Storage.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/queue-storage.png)

* Queues in Azure Queue Storage can contain millions of messages.
* The number and size of queues is limited only by the capacity of the Azure storage account that owns the Queue Storage.
* Messages in Queue Storage can be securely accessed from anywhere in the world by using a simple REST-based interface.
* Queues generally provide increased reliability, guaranteed message delivery, and transactional support.

### Things to know about Azure Service Bus

[Azure Service Bus](/en-us/azure/service-bus-messaging/service-bus-messaging-overview) is a fully managed enterprise message broker. Service Bus is used to decouple applications and services from each other. Review the following benefits characteristics of the service.

* Azure Service Bus supports *message queues* and *publish-subscribe topics*.
* Azure Service Bus lets you load-balance work across competing workers.
* You can use Service Bus to safely route and transfer data and control across service and application boundaries.
* Service Bus helps you coordinate transactional work that requires a high degree of reliability.

#### Message queues

[Azure Service Bus message queues](/en-us/azure/service-bus-messaging/service-bus-queues-topics-subscriptions#queues) is a message broker system built on top of a dedicated messaging infrastructure. Like Azure queues, Service Bus holds messages until the target is ready to receive them.

![Illustration that shows a sender and receiver communicating through a message queue.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/service-bus-queue.png)

Azure Service Bus message queues are intended for enterprise applications, such as an app that uses communication protocols and different data contracts.

#### Business scenario

Consider the scenario where a customer is watching a video on an app. The app supports both user history and fan lists. You can support both actions by using publish-subscribe topic attributes:

* The mobile app sends a message to the `Watched` topic.
* The topic has two subscriptions. The first subscription completes the `UpdateUserWatchHistory` action. A second subscription completes the `UpdateProductFanList` action.
* Each subscription for the `Watched` topic receives its own copy of the message.

### Things to consider when choosing messaging services

Each Azure messaging solution has a slightly different set of features and capabilities. You can choose one solution or use both to fulfill your design requirements. Review the following scenarios, and think about which messaging solutions can benefit the Tailwind Traders application architecture.

| Messaging solution | Example scenarios |
| --- | --- |
| **Azure Queue Storage** | *You want a simple queue to organize messages*.   *You need an audit trail of all messages that pass through the queue*.   *The queue storage exceeds 80 GB*.   *You'd like to track progress for processing a message inside of the queue*. |
| **Azure Service Bus**   *message queues* | *You require an at-most-once delivery guarantee*.   *You require at-least-once message processing (PeekLock receive mode)*.   *You require at-most-once message processing (ReceiveAndDelete receive mode)*.   *You want to group messages into transactions*.   *You want to receive messages without polling the queue*.   *You need to handle messages larger than 64 KB*.   *The queue storage doesn't exceed 80 GB*.   *You'd like to publish and consume batches of messages*. |
| **Azure Service Bus**   *publish-subscribe topics* | *You need multiple receivers to handle each message*.   *You expect multiple destinations for a single message but need queue-like behavior*. |

Tip

Continue your learning with the [Discover Azure message queues](/en-us/training/modules/discover-azure-message-queue/) module.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (4/11): Design an Azure Event Hubs messaging solution

[Read in English](#)

# Design an Azure Event Hubs messaging solution

Certain applications produce a massive number of events from almost as many sources. These application scenarios are often referred to as *Big Data*. Big Data can require extensive infrastructure.

Suppose you're designing the architecture for a Tailwind Traders home security monitoring application. Each security system has a dozen or more cameras sensors. Before the house can be deemed secure, the sensors and cameras are connected to a test harness and put through their paces. Additionally, cached video camera footage data is streamed when the security system is connected to the datacenter monitoring headquarters.

For this architecture, you might choose a messaging solution that uses *event hubs*. Event hubs can receive and process millions of events per second. Data sent to an event hub can be transformed in real time and stored for later analysis. This on-demand video from the Developer course provides a nice overview of Event Hubs.

### Things to know about Azure Event Hubs

[Azure Event Hubs](/en-us/azure/event-hubs/event-hubs-about) is a fully managed, big data streaming platform and event ingestion service. Let's review the characteristics of the service:

* Azure Event Hubs supports real time data ingestion and microservices batching on the same stream.
* You can send and receive events in many different languages. Messages can also be received from Azure Event Hubs by using Apache Storm.
* Events received by Azure Event Hubs are added to the end of its data stream.

  + The data stream orders events according to the time the event is received.
  + Consumers can seek along the data stream by using time offsets.
* Event Hubs implements a *pull* model that differentiates it from other messaging services like Azure Service Bus queues.

  + Event Hubs holds each message in its cache and allows it to be read.
  + Messages remain for other consumers.
* Event Hubs doesn't have a built-in mechanism to handle messages that aren't processed as expected.
* Azure Event Hubs scales according to the number of [purchased throughput (processing) units](https://azure.microsoft.com/pricing/details/event-hubs/). Performance features vary for each pricing tier, such as Basic, Standard, or Premium.

#### Business scenario

Let's examine how Azure Event Hubs and other Azure services can contribute to the architecture for the home security monitoring application.

![Diagram that shows how Azure Event Hubs and other Azure services contribute to the architecture for a data streaming application.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/event-hubs-integration.png)

* Azure Event Hubs captures streaming video camera footage data from the camera and sensor testing equipment.
* Azure Blob Storage stores the video and sensor test data.
* Azure Stream Analytics identifies patterns in the video and sensor test data.
* Power BI makes decisions for monitoring alerts and improving security based on the test data patterns.

### Things to consider when using Azure Event Hubs

As you plan for how Azure Event Hubs can be a part of your messaging solution, consider the following points.

* **Consider common implementations**. Identify whether your application scenario is suited for event-hubs messaging. There are several common scenarios where Azure Event Hubs is a great messaging solution. Event Hubs is ideal for live dashboarding, supporting analytics pipelines like clickstreams, and detecting anomalies like fraud or outlier actions. Event hubs are also a good solution for processing transactions with real-time analysis and archiving data.
* **Consider language and framework integration**. Azure Event Hubs supports sending and receiving events in many different languages. The robust language and framework support makes it easy to integrate Event Hubs with other Azure and non-Azure services.
* **Consider pricing tier and throughput units**. Choose the pricing tier that offers the features and capabilities required by your application. Control how your Azure Event Hubs implementation scales by purchasing the necessary throughput or processing units. A single throughput unit equates to:

  + **Ingress**: Up to 1 MB per second or 1,000 events per second (whichever comes first)
  + **Egress**: Up to 2 MB per second or 4,096 events per second
* **Consider pull model benefits**. Investigate how the pull model implemented by Event Hubs can benefit your application communication. Event Hubs holds a message in its cache and allows it to be read. When a message is read, it isn't deleted. The message remains for other consumers.
* **Consider message failures**. Remember Azure Event Hubs doesn't handle messages that aren't processed as expected. Suppose a message consumer malfunctions because of data format. Event Hubs won't detect this issue. The message remains until its `time-to-live` setting expires.
* **Consider data stream access**. Event Hubs adds received events to the end of its data stream, and the events are ordered according to the time they're received. Event consumers can seek along the data stream by using time offsets.

Tip

Learn more with the [Explore Azure Event Hubs](/en-us/training/modules/azure-event-hubs/) module.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (5/11): Design an event-driven solution

[Read in English](#)

# Design an event-driven solution

An event-driven architecture enables you to connect to the core application without needing to modify the existing code. When an event occurs, you can react with specific code to respond to the event. An event-driven application uses the *send and forget* principle. An event is sent toward the next system, which can be another service, an event hub, a stream, or a message broker.

Let's reconsider our design for the Tailwind Traders product demo application, and examine how to use a Web API that runs in Azure. When a new product review or demo video is uploaded, we need to notify all mobile apps on user devices around the world that are interested in the products. Azure Event Grid is an ideal solution for this requirement.

* The publisher of the review or video doesn't need to know about any subscribers who are interested in the affected products.
* We want to have a one-to-many relationship where we can have multiple subscribers. Subscribers can optionally decide whether they're interested in the affected products.

### Things to know about Azure Event Grid

[Azure Event Grid](/en-us/azure/event-grid/overview) is a fully managed event routing service that runs on [Azure Service Fabric](/en-us/azure/service-fabric/service-fabric-overview). Event Grid exists to make it easier to build event-based and serverless applications on Azure.

Review the following characteristics of the service.

* Azure Event Grid aggregates all your events and provides routing from any source to any destination.
* Event Grid distributes events from sources like Azure Blob Storage accounts.
* Events are distributed to handlers like Azure functions and webhooks.
* The service manages the routing and delivery of events from many sources. The management helps to minimize cost and latency by eliminating the need for polling.

#### How Azure Event Grid works

The following illustration shows how Azure Event Grid manages the event process from multiple event sources to multiple event handlers.

![Ilustrationg shows how Azure Event Grid manages the event process from multiple event sources to multiple event handlers.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/event-grid.png)

* An event source such as Azure Blob Storage tags events with one or more topics, and sends events to Azure Event Grid.
* An event handler such as Azure Functions subscribes to topics they're interested in.
* Event Grid examines topic tags to decide which events to send to which handlers.
* Event Grid forwards relevant events to subscribers.
* Event Grid reacts when an event happens. However, the actual object that was changed (text file, video, audio, and so on) isn't part of the event data. Instead, Event Grid passes a URL or identifier to reference the changed object.

### Things to consider when using Azure Event Grid

Azure Event Grid can be an ideal solution for an event-driven application architecture. As you review the following considerations, think about how Event Grid can benefit the Tailwind Traders application architecture.

* **Consider multiple services**. Choose one or multiple Azure services to fulfill your design requirements.

  | Azure service | Purpose | Message or Event | Usage scenario |
  | --- | --- | --- | --- |
  | **Azure Event Grid** | Reactive programming | Event distribution (discrete) | *React to status changes* |
  | **Azure Event Hubs** | Big data pipeline | Event streaming (series) | *Conduct telemetry and distributed data streaming* |
  | **Azure Service Bus** | High-value enterprise messaging | Message | *Fulfill order processing and financial transactions* |
* **Consider distinct roles for services**. Investigate using Azure services side by side to fulfill distinct roles. An e-commerce site can use Azure Service Bus to process an order, Azure Event Hubs to capture site telemetry, and Azure Event Grid to respond to events like an item being shipped.
* **Consider linking services**. Link Azure services together to form an event and data pipeline stream. In this scenario, Azure Event Grid responds to events in other services. The following illustration demonstrates how several Azure services can be linked together as an event and data pipeline to stream data.

  ![Illustration that shows how Azure Event Hubs, Event Grid, and Functions link together to respond to events and stream data.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/services-integration.png)

Tip

Consider reviewing the [Explore Azure Event Grid](/en-us/training/modules/azure-event-grid/) module.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (6/11): Design a caching solution

[Read in English](#)

# Design a caching solution

*Caching* is a common technique that aims to improve the performance and scalability of a system. Caching temporarily copies frequently accessed data to fast storage located close to the application. When the fast data storage is located closer to an application than its original data store, caching can significantly improve response times for client applications by serving data more quickly.

Caching is most effective when a client instance repeatedly reads the same data, especially when the following conditions apply to the original data store:

* The original data store remains relatively static.
* It's subject to a high level of contention.
* It's far away, and network latency can result in slow access to the store.

Suppose Tailwind Traders is adding a new feature to the product demo application to increase customer traffic to their retail website. The event feature adds a banner to the top of the mobile app to announce special offers and limited product discounts. New offers are posted on the hour, and the remaining product availability for each offer is updated after every order is processed. The first customer to respond to a new offer receives a double discount! Customers are encouraged to check their mobile app frequently for updates to the offers and product availability. To implement this new feature, you need to design a caching solution that can support in-memory fast read and writes.

### Things to know about Azure Cache for Redis

[Azure Cache for Redis](/en-us/azure/azure-cache-for-redis/cache-overview) provides an in-memory data store based on the Redis software. Redis improves the performance and scalability of an application that uses back-end data stores heavily. It's able to process large volumes of application requests by keeping frequently accessed data in the server memory, which can be written to and read from quickly. Redis brings a critical low-latency and high-throughput data storage solution to modern applications.

Let's review the characteristics of the service:

* Azure Cache for Redis offers two implementation options for developers:

  + The Redis open source (OSS Redis)
  + A commercial product from Redis Labs (Redis Enterprise) as a managed service
* Azure Cache for Redis provides secure and dedicated Redis server instances and full Redis API compatibility.
* You can use Azure Cache for Redis as a distributed data or content cache, session store, or message broker.
* Deploy Azure Cache for Redis as a standalone or with other Azure database services, such as Azure SQL or Azure Cosmos DB.

#### How Azure Cache for Redis works

Azure Cache for Redis is hosted on Azure, and usable by any application within or outside of Azure. As indicated in the following graphic, Azure Cache for Redis can help improve performance in apps that interface with many database solutions, including Azure SQL Database, Azure Cosmos DB, and Azure Database for MySQL.

![Illustration that shows a typical use case for Azure Cache for Redis.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/azure-cache-for-redis.png)

### Things to consider when using Azure Cache for Redis

Azure Cache for Redis improves application performance by supporting common application architecture patterns. As you review the following patterns, consider patterns that might be exhibited in the Tailwind Traders application architecture. Think about how Azure Cache for Redis can supply the pattern requirements.

| Pattern | Scenario | Solution |
| --- | --- | --- |
| **Data cache** | *Databases are often too large to load directly into a cache*. | It's common to use the *cache-aside* pattern to only load data into the cache as needed. When the system makes changes to the data, the system can also update the cache, which is then distributed to other clients. Additionally, the system can set an expiration on data, or use an eviction policy to trigger data updates into the cache. |
| **Content cache** | *Many web pages are generated from templates that use static content such as headers, footers, banners. These static items shouldn't change often*. | Using an in-memory cache provides quick access to static content compared to back-end datastores. This pattern reduces processing time and server load and allows web servers to be more responsive. A content cache can allow you to reduce the number of servers needed to handle loads. Azure Cache for Redis provides the *Redis Output Cache Provider* to support this pattern with ASP.NET. |
| **Session store** | *A session store is commonly used with shopping carts and other user history data that a web application might associate with user cookies. Storing too much in a cookie can have a negative effect on performance as the cookie size grows and is passed and validated with every request*. | A typical solution uses the cookie as a key to query the data in a database. It's faster to use an in-memory cache like Azure Cache for Redis to associate information with a user than interacting with a full relational database. |
| **Job and message queuing** | *Some application operations take significant time to complete, which might prevent other unrelated jobs or messages from starting*. | Applications often add tasks to a queue when the operations associated with the request take time to execute. Longer running operations are queued to be processed in sequence, often by another server. This method of deferring work is called *task queuing*. Azure Cache for Redis provides a distributed queue to enable this pattern in your application. |
| **Distributed transactions** | *Applications sometimes require a series of commands against a back-end datastore to execute as a single atomic operation. All commands must succeed, or all commands must be rolled back to the initial state*. | Azure Cache for Redis supports executing a batch of commands as a single transaction. |

---

> **Context**: Module (2/4): Design an application architecture

### Unit (7/11): Design API integration

[Read in English](#)

# Design API integration

Publishing an API is a great way to increase market share, generate revenue, and foster innovation. However, maintaining even one API brings significant challenges, such as onboarding users, managing revisions, and implementing security.

Developers need a way to reduce the complexity involved in supporting numerous APIs and their management. They require an API Management technology that can serve as a *front door* for all their APIs. They need tools to implement security, manage revisions, and perform analytics.

Suppose Tailwind Traders started a new service for premier subscribers to request home delivery, product assembly, and in person assistance for promoted products. The service is available in the mobile app and the online retail website. Customers browse the list of promoted products, and place their order. Tailwind Traders connects with contracted specialists who deliver and assemble the product, and provide the customer with hands on instruction.

The backbone of the new service is a large collection of published APIs, some of which are used by the following entities:

* Tailwind Traders mobile app and online website
* IoT devices on the delivery vehicles
* Vendor product specialists
* Tailwind Traders in-house development teams
* Tailwind Traders employees, such as business analysts

Each published API resides on a different server. Each API has its own process for onboarding users, and its own policies for security, revisions, analytics, and more. You're looking for an Azure solution that can help reduce this complexity.

### Things to know about Azure API Management

[Azure API Management](/en-us/azure/api-management/api-management-key-concepts) is a cloud service platform that lets you publish, secure, maintain, and analyze all your APIs. The following diagram shows how Azure API Management serves as a front door for an organization's APIs, and routes to the server where the APIs are deployed.

![Illustration that shows how Azure API management serves as a front door for an organization's APIs.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/api-management.png)

Important

Azure API Management doesn't host your actual APIs. Your APIs remain where they were originally deployed.

Azure API Management serves as a front door for your APIs. In this way, Azure API Management is said to **decouple your APIs**.
You set API policies and other management options in Azure, while leaving your deployed back-end APIs untouched.

### Things to consider when using Azure API Management

To determine whether Azure API Management is a suitable choice for managing and publishing your organization's inventory of APIs, there are three essential criteria to consider: number of APIs, rate of API changes, and API administration load. If you have a large number of deployed APIs that you revise frequently and require significant administrative overhead, Azure API Management is a strong solution. But for scenarios that involve small, static, or simple API deployments, Azure API Management might not be the correct choice.

Review the following criteria, and think about what APIs and API management are required to support the Tailwind Traders applications.

* **Consider number of APIs**. Identify how many APIs you need to manage. The more APIs you deploy, the greater the need for deployment standardization, and centralization of API control.
* **Consider rate of API changes**. Determine the rate at which your organization plans to implement API revisions and versions. The faster you create API revisions and publish new API versions, the greater the need for a robust, and flexible versioning control system.
* **Consider API administration load**. Define how much policy overhead you need to apply to your APIs. Policies include usage quotas, call rate limits, request transformations, and request validation. The more configurations and options your APIs require, the greater the need for standardized, and centralized policy implementations.
* **Consider standardizing disparate APIs**. Use an API management solution to standardize API specs, generate documentation, and create a consistent base URL for ease of use. Azure API Management can provide consistent analytics across multiple APIs and ensure compliance across all APIs.
* **Consider centralized API management**. Bring multiple APIs under a single administrative umbrella with Azure API Management and centralize all API operations. Without an API management service, each API is on its own in terms of administration, deployment, and developer access. A centralized model results in less duplicated effort and increases efficiency.
* **Consider enhanced API security**. Azure API Management was designed with API security in mind. Use the service to manage permissions and access, and protect your APIs from malicious usage. Azure API Management helps to achieve all corporate and government-related compliance.

Tip

There's a lot more to learn in the [Explore API Management](/en-us/training/modules/explore-api-management/) module.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (8/11): Design an automated app deployment solution

[Read in English](#)

# Design an automated app deployment solution

With the move to the cloud, many teams adopt agile development methods. These teams must iterate quickly and repeatedly deploy their solutions to the cloud. Teams must be assured their infrastructure is in a reliable state. Application code must be managed through a unified process.

To meet these challenges in your design for Tailwind Traders, you're investigating how to automate deployments by using the practice of [infrastructure as code](/en-us/devops/deliver/what-is-infrastructure-as-code). Let's explore two Azure solutions for deployment and automation of your applications: Azure Resource Manager templates and Azure Automation.

### Things to know about Azure Resource Manager templates

[Azure Resource Manager (ARM) templates](/en-us/azure/azure-resource-manager/templates/overview) are files that define the infrastructure and configuration for your deployment. When you write an ARM template, you take a declarative approach to your resource provisioning. ARM templates describe each resource in the deployment, but they don't describe how to deploy the resources.

There are many benefits to using ARM templates for your resource provisioning. As you review the benefits, think about how ARM templates can be used in the Tailwind Traders architecture solution.

* ARM templates are *idempotent*, which means you can repeatedly deploy the same template and get the same result.
* When an ARM template deployment is submitted to Azure Resource Manager, the resources in the ARM template are deployed in parallel. This orchestration feature process allows deployments to finish faster.
* The `WhatIf` parameter available in PowerShell and the Azure CLI allows you to preview changes to your environment before deploying the ARM template. This parameter details any creations, modifications, and deletions made by the template.
* ARM templates submitted to Resource Manager are validated before the deployment process. This validation alerts you to any errors in your template before resource provisioning.
* You can break up your ARM templates into smaller components and link them together at deployment.
* Your ARM templates can be integrated into multiple CI/CD tools like Azure Pipelines and GitHub Actions.
* With deployment scripts, you can run Bash or PowerShell scripts from within your ARM templates. Through extensibility, you can use a single template to deploy a complete solution.

#### ARM template formats

There are two formats available for ARM templates and Azure resource deployments, JSON and Bicep. JavaScript Object Notation (JSON) is an open-standard file format that multiple languages can use. Bicep is a domain-specific language that was recently developed for authoring templates by using an easier syntax. You can use the Bicep CLI to decompile any JSON template into a Bicep template.

### Things to know about Azure Bicep templates

[Bicep](/en-us/azure/azure-resource-manager/bicep/overview) is an ARM template language that's used to declaratively deploy Azure resources. Bicep is a domain-specific language designed for a specific scenario or domain. Bicep is used to create ARM templates.

![Illustration that shows the process of authoring with a Bicep ARM template via a JSON ARM template to Azure.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/bicep-to-json.png)

There are many reasons to choose Bicep as the main tool set for your infrastructure as code deployments.

* Bicep is native to the Azure ecosystem. When new Azure resources are released or updated, Bicep supports those features on day one.
* JSON and Bicep templates are fully integrated within the Azure platform. With Resource Manager-based deployments, you can monitor the progress of your deployment in the Azure portal.
* Bicep is a fully supported product with Microsoft Support.
* All state is stored in Azure. Users can collaborate and have confidence their updates are handled as expected.
* If you're already using JSON templates as your declarative template language, it isn't difficult to transition to Bicep. You can use the Bicep CLI to decompile any template into a Bicep template.

### Things to know about Azure Automation

[Azure Automation](/en-us/azure/automation/automation-intro) delivers a cloud-based automation and configuration service that supports consistent management across your Azure and non-Azure environments. Azure Automation gives you complete control in three service areas: process automation, configuration management, and update management. Let's examine the details of this service, and consider how it can be implemented in the Tailwind Traders application architecture.

| Service | Description |
| --- | --- |
| **Process automation** | Process automation enables you to automate frequent, time-consuming, and error-prone cloud management tasks. This service helps you focus on work that adds business value. By reducing errors and boosting efficiency, it also helps to lower your operational costs. The service allows you to author runbooks graphically in PowerShell or by using Python. |
| **Configuration management** | Configuration management enables access to two features, Change Tracking and Inventory and Azure Automation State Configuration. The service supports change tracking across services, daemons, software, registry, and files in your environment. The change tracking helps you diagnose unwanted changes and raise alerts. |
| **Update management** | The update management service includes the Update Management feature for Windows and Linux systems across hybrid environments. The feature allows you to create scheduled deployments that orchestrate the installation of updates within a defined maintenance window. |

Tip

Continue your learning in the [Deploy Azure infrastructure by using JSON ARM templates](/en-us/training/modules/create-azure-resource-manager-template-vs-code/) module.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (9/11): Design an app configuration management solution

[Read in English](#)

# Design an app configuration management solution

Traditionally, shipping a new application feature requires a complete redeployment of the application itself. Testing or deployment of a feature often requires multiple versions of the application. Each deployment might require different configurations, credentials, changing settings or parameters for testing.

Configuration management is a modern software-development practice that decouples configuration from code deployment and enables quick changes to feature availability on demand. Decoupling configuration as a service enables systems to dynamically administer the deployment lifecycle.

Let's examine an Azure solution that can help you focus on deployment issues.

### Things to know about Azure App Configuration

[Azure App Configuration](/en-us/azure/azure-app-configuration/overview) provides a service to centrally manage application settings and feature flags. You can use App Configuration to store all the settings for your application and secure their accesses in one place.

App Configuration offers many benefits for an application architecture. As you review the features, consider how Azure App Configuration can support deployment for the Tailwind Traders applications.

* Azure App Configuration is a fully managed service that can be set up in minutes, and supports native integration with popular frameworks.
* App Configuration offers flexible key representations and mappings, and point-in-time replay of settings.
* App Configuration has a dedicated UI for feature flag management, and supports resource tagging with labels.
* You can compare two sets of configurations on custom-defined dimensions.
* App Configuration provides enhanced security through Microsoft Entra managed identities for Azure resources.
* Sensitive information can be encrypted at rest and in transit.
* Azure App Configuration works in both development and production environments.

#### Development

An Azure App Configuration development environment consists of Visual Studio, Visual Studio Code, and the Azure CLI. These components are linked to Microsoft Entra ID, App Configuration, and Azure Key Vault.

![Diagram of a development environment with Visual Studio, Visual Studio Code, and the Azure CLI. The components are linked to Microsoft Entra ID, App Configuration, and Key Vault.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/app-config-development.png)

#### Production

An Azure App Configuration production environment consists of Azure and Microsoft Entra managed identities for Azure resources with related Azure services. These components are linked to Microsoft Entra ID, App Configuration, and Key Vault.

![Diagram of a production environment with Azure and Microsoft Entra managed identities for Azure resources with related Azure services. The components are linked to Microsoft Entra ID, App Configuration, and Key Vault.](https://learn.microsoft.com/en-us/training/wwl-azure/design-application-architecture/media/app-config-production.png)

---

> **Context**: Module (2/4): Design an application architecture

### Unit (10/11): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders is advancing work on its customer rewards game. With each purchase, customers are offered a chance to win cash or prizes. You're asked to provide input on engineering requirements to enable the game features.

* **Transaction processing**. When a customer makes a purchase, the order details should be grouped into a single transaction in the game.
* **Update management**. The developers of the game expect scheduled software deployments and installation of updates within a defined maintenance window.
* **Event handling**. During game play, millions of events are expected per second. Customers should expect a low latency on responses. The stream should be saved to Azure Blob Storage.

### Answer the following questions

Choose the best response for each question.

1.

Which Azure solution can supply transaction processing for the game?

Azure Queue Storage queues

Azure Service Bus queues

Azure Service Bus topics

2.

What option do you recommend for the software requirements?

Azure Resource Manager (ARM) templates

Azure Bicep

Azure Automation

3.

How should the events be handled in the game?

Azure Event Hubs

Azure Event Grid

Azure IoT Hub

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/4): Design an application architecture

### Unit (11/11): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to evaluate and design an effective AI-ready application architecture. You explored Azure solutions for exchanging messages, automating application deployment, and managing application configuration. You reviewed how to integrate Azure services with your applications by using APIs, and how to provide appropriate caching. You discovered how to use Azure services to create a scalable, efficient, event-driven solution.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* What is the difference between Azure messaging architecture and an Azure event-driven messaging architecture? Provide some examples.
* Iâm looking for a detailed comparison between Azureâs messaging and event-driven messaging architectures. Could you explain the key differences and provide two real-world examples for each, focusing on scenarios where they would be most effectively applied?
* Tabulate the differences, pros, and cons between Azure Queues, Azure Service Bus queues, and Azure Service Bus topics.
* Compare and contrast the pros and cons of Azure Event Hubs and Azure Event Grid. Provide some examples.

## Learn more with Azure documentation

* Read about [Azure Queue Storage](https://azure.microsoft.com/services/storage/queues/).
* Read about [Azure Service Bus](https://azure.microsoft.com/services/service-bus/).
* Read about [Azure Event Grid](https://azure.microsoft.com/services/event-grid/).
* Discover [Azure Resource Manager (ARM) templates](/en-us/azure/azure-resource-manager/templates/overview).
* Discover [Azure Automation](/en-us/azure/automation/automation-intro).
* Discover [Azure App Configuration](/en-us/azure/azure-app-configuration/overview).
* Discover [Azure API Management](/en-us/azure/api-management/api-management-key-concepts).
* Discover [Azure Cache for Redis](/en-us/azure/azure-cache-for-redis/cache-overview).

## Learn more with self-paced training

* Explore [API Management](/en-us/training/modules/explore-api-management/)
* Complete an [introduction to Azure Event Hubs](/en-us/training/modules/intro-to-event-hubs/).
* Complete an [introduction to infrastructure as code by using Bicep](/en-us/training/modules/introduction-to-infrastructure-as-code-using-bicep/).
* Explore [message queues and stream processing](/en-us/training/modules/cmu-message-queues-streams/).

## Learn more with optional hands-on exercises

* Practice [creating an Azure Service Bus queue and topic (sandbox)](/en-us/training/modules/implement-message-workflows-with-service-bus/3-exercise-implement-a-service-bus-topic-and-queue).
* Deploy [Azure infrastructure by using JSON ARM templates (sandbox)](/en-us/training/modules/create-azure-resource-manager-template-vs-code/).

---


## Module (3/4): Design network solutions

> **Context**: Module (3/4): Design network solutions

### Unit (1/10): Introduction

[Read in English](#)

# Introduction

Azure Architects need to design and recommend AI-ready network solutions. Global organizations are seeking cloud-based solutions to improve their business and foster growth into new markets. They need solutions that can offer robust and reliable user experiences in a global environment.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. It operates retail hardware stores across the globe and online. Tailwind Traders specializes in competitive pricing, fast shipping, and a large range of items. The company is looking at cloud technologies to improve their business operations and enable growth into new markets. The company hopes that by moving to the cloud, it can enhance its shopping experience to further differentiate itself from competitors.

As a member of the enterprise IT team, you're helping to define the strategy to migrate some company workloads to Azure. You need to identify the required networking components and design the network infrastructure. Tailwind Traders operations are global, so they expect to use multiple Azure regions to host its applications. Most of these applications have dependencies on infrastructure and data services, which should also reside in Azure. Internal applications migrated to Azure must remain accessible to Tailwind Traders users. Internet-facing applications migrated to Azure must remain accessible to any external customer.

## Learning objectives

In this module, you learn how to:

* Recommend an AI-ready network architecture solution based on workload requirements.
* Design for on-premises connectivity to Azure Virtual Network.
* Design for Azure network connectivity services.
* Design for application delivery services.
* Design for application protection services.

## Skills measured

The content in the module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design infrastructure solutions

* Design network solutions

  + Recommend a connectivity solution that connects Azure resources to the internet.
  + Recommend a connectivity solution that connects Azure resources to on-premises networks.
  + Recommend a solution to optimize network performance.
  + Recommend a solution to optimize network security.
  + Recommend a load-balancing and routing solution.

## Prerequisites

* Working experience with enterprise networking.
* Conceptual knowledge of software defined networking and hybrid connectivity.

---

> **Context**: Module (3/4): Design network solutions

### Unit (2/10): Recommend a network architecture solution based on workload requirements

[Read in English](#)

# Recommend a network architecture solution based on workload requirements

Azure offers several AI-ready [networking services](/en-us/azure/networking/fundamentals/networking-overview#connect) with capabilities that can be used together or separately to support workload requirements. You can connect Azure resources and on-premises resources, protect your applications, and deliver your applications.

Tailwind Traders is currently running its workloads on-premises in its datacenter. In your strategy for migrating some of the company workloads to Azure, you need to make networking design decisions to properly support the workloads and services. In order to recommend a network architecture, you need to consider how workload requirements translate to network requirements.

### Things to know about network requirements

As you plan your networking solution, there are several requirements you need to consider.

* **Naming**: Define a naming convention that you can use consistently when naming resources to make it easier to manage several network resources over time.
* **Regions**: Determine the Azure regions for your resources according to the physical locations of the consumers of your resources. A virtual network is scoped to a single region/location. However, multiple virtual networks from different regions can be connected together by using Virtual Network peering.
* **Subscriptions**: Plan out how many Azure subscriptions are required to meet your workload requirements, considering you can implement multiple virtual networks within each Azure subscription and Azure region.
* **IP addresses**: Specify a custom private IP address space by using public and private (RFC 1918) addresses. Azure assigns resources in a virtual network a private IP address from the address space that you assign.
* **Segmentation**: Segment your virtual networks with subnets based on workload and security requirements.
* **Filtering**: Define your network security and traffic filtering strategy for your workloads.

### Things to consider when defining workload requirements

There are many considerations to review as you plan your network according to the workload requirements for Tailwind Traders.

* **Consider segmentation options for your virtual networks**. Each subnet must have a unique address range, specified in CIDR format, within the address space of the virtual network. The address range can't overlap with other subnets in the virtual network. The following table shows how to segment a virtual network with an address space of 10.245.16.0/20 into subnets based on a three-tiered application.

  | Subnet | CIDR | Addresses | Usage |
  | --- | --- | --- | --- |
  | DEV-FE-EUS2 | 10.245.16.0/22 | 1019 | Front-end or web-tier virtual machines |
  | DEV-APP-EUS2 | 10.245.20.0/22 | 1019 | Application-tier virtual machines |
  | DEV-DB-EUS2 | 10.245.24.0/23 | 507 | Database virtual machines |
* **Consider required interfaces and IP addresses**. Identify how many network interfaces and private IP addresses you require in your virtual network. There are limits to the number of network interfaces and private IP addresses that you can have within a virtual network.
* **Consider network security groups**. You can filter network traffic to and from resources in a virtual network by using network security groups and network virtual appliances. You can control how Azure routes traffic from subnets.
* **Consider network traffic routing**. Azure routes network traffic between all subnets in a virtual network, by default. You can override some of Azure's system routes with custom routes.

## Best practices

Review the following recommended best practices for working with virtual networks and subnets.

### Plan IP addressing for virtual networks

When you create virtual networks as part of your migration, plan out your virtual network IP address space. Virtual networks allow for the use of 65,536 IP addresses.

* Assign an address space that isn't larger than a CIDR range of /16 for each virtual network. If you assign a smaller prefix than /16, such as a /15, which has 131,072 addresses, the excess IP addresses become unusable elsewhere. It's important not to waste IP addresses, even if they're in the private ranges defined by RFC 1918.
* Don't overlap the virtual network address space with on-premises network ranges. Overlapping addresses can cause networks that can't be connected, and routing that doesn't work properly.
* If networks overlap, you need to redesign the network. If you absolutely can't redesign the network, network address translation (NAT) can help, but should be avoided or limited as much as possible.

### Implement hub-spoke network topology

A hub and spoke network topology isolates workloads while sharing services, such as identity and security. The hub is an Azure virtual network that acts as a central point of connectivity. The spokes are virtual networks that connect to the hub virtual network by using peering. Shared services are deployed in the hub, while individual workloads are deployed as spokes.

[![Diagram of an example hub and spoke architecture.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/network-hub-spokes-cluster.png)](../../wwl-azure/design-network-solutions/media/network-hub-spokes-cluster.png#lightbox)

* Implement a hub-spoke topology in Azure to centralize common services, such as connections to on-premises networks, firewalls, and isolation between virtual networks. The hub virtual network provides a central point of connectivity to on-premises networks, and a place to host services used by workloads hosted in spoke virtual networks.
* Use spoke virtual networks to isolate workloads with each spoke managed separately from other spokes. Each workload can include multiple tiers, and multiple subnets that are connected with Azure load balancers.
* Configure hub and spoke virtual networks in different resource groups, and even in different subscriptions. When you peer virtual networks in different subscriptions, the subscriptions can be associated to the same, or different, Microsoft Entra ID tenants. You gain decentralized management of each workload, while sharing services maintained in the hub network.

## Check your knowledge

1.

What is a best practice for designing IP addressing for virtual networks?

Assign an address space larger than a CIDR range of /16 for each virtual network.

Overlap the virtual network address space with on-premises network ranges.

Use a hub and spoke network topology to centralize common services.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/4): Design network solutions

### Unit (3/10): Design patterns for Azure network connectivity services

[Read in English](#)

# Design patterns for Azure network connectivity services

Now we examine three common networking patterns for organizing workloads in Azure:

* Single virtual network.
* Multiple virtual networks with peering.
* Multiple virtual networks in a hub-spoke topology.

Each pattern provides a different type of isolation and connectivity. As you review these options, consider which pattern can meet the needs of the Tailwind Traders organization.

## Pattern 1: Single virtual network

In the first pattern, all components of your workload (or in some cases your entire IT footprint) are placed in a single virtual network. This option is possible if you're operating solely in a single region because a virtual network can't span multiple regions.

The entities you would most likely use to create segments in the virtual network are network security groups (NSGs). You could also use application security groups (ASGs) to simplify administration.

![Diagram with two virtual networking in a single region.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/single-network.png)

Here's how you might implement a single virtual network pattern:

* One subnet (`Subnet 1`) can contain your database workloads.
* Another subnet (`Subnet 2`) can contain your web workloads.
* To govern subnet traffic, you can implement NSGs to specify that `Subnet 1` can talk only with `Subnet 2`, and `Subnet 2` can talk to the internet.
* You can enforce segmentation by using an NVA from Azure Marketplace or Azure Firewall.
* You can modify the pattern to segment and support many different workloads.

## Pattern 2: Multiple virtual networks with peering

The second pattern extends the single virtual network pattern to support multiple virtual networks with potential peering connections. This option lets you group applications into separate virtual networks, or implement a presence in multiple Azure regions.

![Diagram with two virtual networking in different regions.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/multiple-network.png)

This pattern provides built-in segmentation through virtual networks because you must explicitly peer one virtual network to another for them to communicate. (Keep in mind that [Azure Virtual Network peering](/en-us/azure/virtual-network/virtual-network-peering-overview) connectivity isn't transitive.) You can add more segmentations within a virtual network in a manner similar to pattern 1 by using NSGs in the virtual networks.

## Pattern 3: Multiple virtual networks in hub-spoke topology

The third pattern is a more advanced virtual network organization, where you choose a virtual network in a given region as the hub for all the other virtual networks in that region.

![Diagram of a hub spoke network.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/hub-spoke-design.png)

The connectivity [between the hub virtual network and its spoke virtual networks](/en-us/azure/architecture/networking/guide/spoke-to-spoke-networking) is achieved by using Virtual Network peering. All traffic passes through the hub virtual network, and it can act as a gateway to other hubs in different regions. You set up your security posture at the hubs, so they get to segment and govern the traffic between the virtual networks in a scalable way.

One benefit of this pattern is that as your network topology grows, the security posture overhead doesn't grow (except when you expand to new regions).

## Compare patterns

The following table compares capabilities of the three networking patterns. Review the details, and think about which patterns are applicable to the network topology for Tailwind Traders.

| Compare | Single virtual network | Multiple networks with peering | Multiple networks in hub-spoke topology |
| --- | --- | --- | --- |
| **Connectivity/Routing** (how segments communicate) | System routing provides default connectivity to any workload in any subnet. | System routing provides default connectivity to any workload in any subnet. | No default connectivity between spoke virtual networks. A layer 3 router (such as Azure Firewall) in the hub virtual network is required to enable connectivity. |
| **Network-level traffic filtering** | Traffic is allowed by default. NSG can be used for filtering. | Traffic is allowed by default. NSG can be used for filtering. | Traffic between spoke virtual networks is denied by default. Azure Firewall configuration can enable selected traffic. |
| **Centralized logging** | NSG logs for the virtual network. | Aggregate NSG logs across all virtual networks. | Azure Firewall logs to Azure Monitor all accepted/denied traffic sent via a hub. |
| **Unintended open public endpoints** | DevOps can accidentally open a public endpoint via incorrect NSG rules. | DevOps can accidentally open a public endpoint via incorrect NSG rules. | A spoke virtual network open port doesn't allow access. The return packet is dropped via stateful firewall (asymmetric routing). |
| **Application level protection** | NSG provides network layer support only. | NSG provides network layer support only. | Azure Firewall supports FQDN filtering for HTTP/S and MSSQL for outbound traffic and across virtual networks. |

For all patterns, the recommended Azure cloud native segmentation control is Azure Firewall. Azure Firewall works across both Azure Virtual Network and subscriptions to govern traffic flows by using layer 3 to layer 7 controls. You can define your communication rules and apply them consistently, such as network X can't talk with network Y and network Z can't access the internet. With Azure Firewall Manager, you can centrally manage policies across multiple Azure firewalls and enable DevOps teams to further customize local policies.

---

> **Context**: Module (3/4): Design network solutions

### Unit (4/10): Design outbound connectivity and routing

[Read in English](#)

# Design outbound connectivity and routing

Part of the planning for your Azure AI-ready network solution includes exploring how to support outbound network connectivity and traffic communication routing.

Around the globe, IPv4 address ranges are in short supply. Trying to purchase an IP address in the v4 range can be an expensive way to grant access to your internet resources. To address this issue, architects use Network Address Translation (NAT) to enable internal resources on a private network to share routable IPv4 addresses. The internal resources use the routable IPv4 addresses to access external resources on a public network. Instead of buying an IPv4 address for each resource that needs internet access, you can use a NAT service to map outgoing requests from your internal resources to external IP addresses. Azure provides this technology via the Azure Virtual Network NAT service.

Azure [routes communication traffic](/en-us/azure/virtual-network/virtual-networks-udr-overview) between your on-premises internal resources and external internet resources by using *route tables*. When you create a virtual network, Azure automatically creates a routing table for each subnet in the network. A routing table contains many different types of routes, including system, service endpoints, and subnet defaults. The table also has route entries for the Border Gateway Protocol (BGP), user-defined routes (UDRs), and routes from other virtual networks.

#### Business scenarios

* Support on-demand outbound-to-internet connectivity without preallocation.
* Configure one or more static public IP addresses for scale.
* Enable configurable idle timeout.
* Allow TCP reset for unrecognized connections.

### Things to know about routing tables and routes

Let's take a closer look at the characteristics of routing tables and the route types.

* **System routes**: When you create a virtual network for the first time without defining any subnets, Azure creates system route entries in the routing table. System routes are defined for a specific location when they're created. System routes can't be modified after they're created, but you can override these routes by configuring UDRs.

  [![Diagram of an example system route architecture.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/system-routes.png)](../../wwl-azure/design-network-solutions/media/system-routes.png#lightbox)
* **User-defined routes (custom)**: When you create one or multiple subnets inside a virtual network, Azure creates default entries in the routing table to enable communication between these subnets within a virtual network. These routes can be modified by using static routes, which are stored as UDRs in Azure. UDRs are also called *custom routes*. You create UDRs in Azure to override Azure's default system routes, or to add more routes to a subnet's route table.

  [![Diagram of an example user defined architecture.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/user-defined-route.png)](../../wwl-azure/design-network-solutions/media/user-defined-route.png#lightbox)
* **Routes from other virtual networks**: When you create a virtual network peering between two virtual networks, a route is added for each address range within the address space of each peered virtual network.
* **Border Gateway Protocol routes**: If your on-premises network gateway exchanges BGP routes with an Azure Virtual Network gateway, a route is added for each route propagated from the on-premises network gateway. These routes appear in the routing table as BGP routes.
* **Service endpoint routes**: The public IP addresses for certain services are added to the route table by Azure when you enable a service endpoint to the service. Service endpoints are enabled for individual subnets within a virtual network. When you enable a service endpoint, a route is only added to the route table for the subnet that belongs to this service. Azure manages the addresses in the route table automatically when the addresses change.
* **Routing order**: When you have competing entries in a routing table, Azure selects the next hop based on the longest prefix match similar to traditional routers. If there are multiple next hop entries with the same address prefix, Azure selects routes in a specific order: UDRs, then BGP routes, and then system routes.

### Things to consider when using routing tables and routes

There are many networking scenarios where defining and overriding routes can be an advantage. Review the following suggestions and consider the routes required to support the Tailwind Traders solution.

* **Consider system routes**. Define system routes for specific locations and scenarios that you don't expect to modify.

  + Route traffic between virtual machines in the same virtual network or between peered virtual networks.
  + Support communication between virtual machines by using a virtual network-to-network VPN.
  + Enable site-to-site communication through Azure ExpressRoute or an Azure VPN gateway.
* **Consider user defined routes**. Create custom UDRs to override Azure's default system routes, or to add more routes to a subnet's route table.

  + Enable filtering of internet traffic by using Azure Firewall or forced tunneling.
  + Flow traffic between subnets through a Network Virtual Appliance (NVA).
  + Define routes to specify how packets should be routed in a virtual network.
  + Define routes that control network traffic and specify the next hop in the traffic flow.
* **Consider overriding routes**. Plan for route overrides to control traffic flow.

  + Flow through NVA: [Configure route tables to force traffic between subnets to flow through an NVA](/en-us/azure/virtual-network/tutorial-create-route-table-portal).
  + Forced tunneling: [Force all internet-bound traffic through an NVA, or on-premises, through an Azure VPN gateway](/en-us/azure/vpn-gateway/vpn-gateway-forced-tunneling-rm).

## Check your knowledge

1.

Which route would you use for a specific location where you don't expect to modify the traffic pattern?

System routes.

User defined routes.

Custom or overriding routes.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/4): Design network solutions

### Unit (5/10): Design for on-premises connectivity to Azure Virtual Network

[Read in English](#)

# Design for on-premises connectivity to Azure Virtual Network

For a successful migration, it's critical to connect on-premises corporate networks to Azure. This method creates an always-on connection known as a *hybrid-cloud network*, where services are provided from the Azure cloud to corporate users.

Let's examine Azure services that provide connectivity from an on-premises network to Azure resources. Let's compare options for connecting an on-premises network to an Azure virtual network.

### Azure VPN Gateway

An [Azure VPN Gateway](/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways) connection is a type of virtual network gateway that sends encrypted traffic between an Azure virtual network and an on-premises location. The encrypted traffic goes over the public internet. There are different configurations available for VPN Gateway connections, such as, site-to-site, point-to-site, or virtual network-to-network.

**Reference architecture**: [Hybrid network with Azure VPN Gateway](/en-us/azure/architecture/reference-architectures/hybrid-networking/#vpn-connection)

### Azure ExpressRoute

[Azure ExpressRoute](/en-us/azure/expressroute/expressroute-introduction) uses a private, dedicated connection through a non-Microsoft connectivity provider. This connection is private. Traffic doesn't go over the internet. The private connection extends your on-premises network into Azure.

**Reference architecture**: [Hybrid network with Azure ExpressRoute](/en-us/azure/architecture/reference-architectures/hybrid-networking/expressroute)

### Azure ExpressRoute with VPN failover

Combine Azure ExpressRoute and Azure VPN Gateway to create a failover to a VPN connection if there's a loss of connectivity in the ExpressRoute circuit.

**Reference architecture**: [Hybrid network with Azure ExpressRoute and VPN failover](/en-us/azure/architecture/reference-architectures/hybrid-networking/expressroute-vpn-failover)

### Azure Virtual WAN and hub-spoke networks

A hub-spoke network topology is a way to isolate workloads while sharing services such as identity and security. The hub is a virtual network in Azure that acts as a central point of connectivity to your on-premises network. Spokes are virtual networks that peer with the hub. Shared services are deployed in the hub, while individual workloads are deployed as spokes.

A hub-spoke architecture can be achieved via a customer-managed hub infrastructure or a Microsoft-managed hub infrastructure. In both cases, spokes are connected to the hub by using virtual network peering. Traffic flows between the on-premises data center and the hub through an ExpressRoute or VPN gateway connection. The main differentiator of this approach is the use of Azure Virtual WAN to replace hubs as a managed service.

Azure Virtual WAN is a networking service that provides optimized and automated branch connectivity to, and through, Azure. Azure regions serve as hubs that you can choose to connect your branches to. You can apply the Azure backbone to also connect branches and enjoy branch-to-VNet connectivity. Azure Virtual WAN brings together many Azure cloud connectivity services such as site-to-site VPN, ExpressRoute, point-to-site user VPN into a single operational interface. Connectivity to Azure VNets is established by using virtual network connections.

**Reference architecture**: [Hub-spoke topology with Azure Virtual WAN](/en-us/azure/architecture/networking/hub-spoke-vwan-architecture)

The Azure Virtual WAN architecture includes the benefits of standard hub-spoke network topology and introduces several advantages:

* Full meshed hub among Azure virtual networks
* Branch-to-Azure connectivity
* Branch-to-branch connectivity
* Mixed use of VPN Gateway and ExpressRoute connections
* Mixed use of user VPN to the site
* Virtual network-to-network connectivity

## Compare services

The following table compares the benefits and challenges of the network connectivity options. Review the scenarios, and think about which services can enhance the network solution for Tailwind Traders.

| Compare | Azure VPN Gateway | Azure ExpressRoute | ExpressRoute + VPN failover | Azure Virtual WAN + hub-spoke |
| --- | --- | --- | --- | --- |
| **Benefits** | - Simple to configure   - High bandwidth available (up to 10 Gbps depending on VPN Gateway SKU) | - High bandwidth available (up to 10 Gbps depending on connectivity provider)   - Supports dynamic scaling of bandwidth to help reduce costs during periods of lower demand (not supported by all connectivity providers)   - Enables direct organizational access to national clouds (depends on connectivity provider) | - High availability if ExpressRoute circuit fails (fallback connection on lower bandwidth network | - Reduced operational overhead by replacing existing hubs with fully managed service   - Cost savings by using managed service, which removes need for NVA   - Improved security via centrally managed secured hubs with Azure Firewall and Virtual WAN   - Separates concerns between central IT (SecOps, InfraOps) and workloads (DevOps) |
| **Challenges** | - Requires on-premises VPN device | - Can be complex to set up   - Requires working with non-Microsoft connectivity provider   - Provider responsible for provisioning network connection   - Requires high-bandwidth routers on-premises | - Complex to configure   - Must set up both VPN connection and ExpressRoute circuit   - Requires redundant hardware (VPN appliances)   - Requires redundant Azure VPN Gateway connection for which you pay charges | **Note**: Azure Virtual WAN is designed to reduce previously listed connectivity challenges. |
| **Scenarios** | - Hybrid apps with light traffic between on-premises hardware and the cloud    - Able to trade slightly extended latency for flexibility and processing power of the cloud | - Hybrid apps running large-scale, mission-critical workloads that require high degree of scalability | - Hybrid apps that require higher bandwidth of ExpressRoute and highly available network connectivity | - Connectivity among workloads requires central control and access to shared services    - Enterprise requires central control over security aspects like a firewall and segregated management for workloads in each spoke |

---

> **Context**: Module (3/4): Design network solutions

### Unit (6/10): Choose an application delivery service

[Read in English](#)

# Choose an application delivery service

Azure offers several AI-ready load-balancing services for distributing your workloads across multiple computing resources. As you review the options, there are several factors to consider in your planning.

### Things to know about load balancing

When selecting an Azure load-balancing service, consider these configuration characteristics.

* **Traffic type**: Are you designing a web (HTTP/HTTPS) application? Is the app public facing or is it private?
* **Global versus regional**: Do you need to load balance virtual machines or containers within a virtual network, or load balance scale unit/deployments across regions, or both?
* **Availability**: Does the service [SLA](https://azure.microsoft.com/support/legal/sla/) meet your requirements?
* **Cost**: What are your cost expectations? You can review the [Azure pricing](https://azure.microsoft.com/pricing/) options. In addition to the cost of the service itself, consider the operations cost for managing a solution built on that service.
* **Features and limits**: What are the overall limitations of each service? You can review the [service limits](/en-us/azure/azure-subscription-service-limits).

In the next unit, we examine features of several load-balancing services, including Azure Front Door, Traffic Manager, Load Balancer, and Application Gateway.

### Things to consider when choosing load balancing

As you review the descriptions of the Azure load-balancing services in the next unit, you can use the following flowchart to help you to find the ideal solution for your application. The flowchart guides you through a set of key decision criteria to reach a recommendation.

Tip

**Treat this flowchart as a starting point.**
Every application has unique requirements, so use these recommendations as a starting point in your planning.

After you identify possible solutions for your requirements, apply the options to your scenarios and do a detailed evaluation. If your application consists of multiple workloads, evaluate each workload separately. A complete solution might incorporate two or more load-balancing solutions.

[![Flowchart for choosing an Azure Load Balancer network solution.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/load-balancer-decision-tree-thumb.png)](../../wwl-azure/design-network-solutions/media/load-balancer-decision-tree.png#lightbox)

---

> **Context**: Module (3/4): Design network solutions

### Unit (7/10): Design for application delivery services

[Read in English](#)

# Design for application delivery services

Azure offers several AI-ready networking services to help deliver applications. In this unit, we examine Front Door, Traffic Manager, Load Balancer, and Application Gateway. Here's a high-level comparison table.

| Feature/Service | Azure Front Door | Application Gateway | Traffic Manager | Load Balancer |
| --- | --- | --- | --- | --- |
| Type | Global | Regional | Global | Regional/Global |
| Layer | Layer 7 (HTTP/HTTPS) | Layer 7 (HTTP/HTTPS) | DNS-based | Layer 4 (TCP/UDP) |
| Primary Use Case | Web traffic load balancing, application acceleration, and global routing | Web application firewall, TLS/SSL termination, and HTTP load balancing | DNS-based traffic routing for high availability and performance | Internal and external load balancing for non-HTTP(S) traffic |
| Key Features | Path-based routing, TLS/SSL offload, Web Application Firewall (WAF), URL-based routing | Path-based routing, TLS/SSL offload, Web Application Firewall (WAF), URL-based routing | DNS-based routing, geographic routing, priority routing, weighted routing | High availability, low latency, zonal and zone-redundant endpoints |
| Scalability | High | High | High | High |
| Cost | Based on data processed and rules applied | Based on data processed, rules applied, and SKU | Based on DNS queries, health checks, and data points processed | Based on rules and data processed |

The different load balancers can work together in your networking architecture.

![Diagram showing an architecture with the different load balancers.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/front-door-application-gateway.png)

### Azure Front Door

[Azure Front Door](/en-us/azure/frontdoor/front-door-overview) lets you define, manage, and monitor the global routing for your web traffic by optimizing for best performance and instant global failover for high availability. With Front Door, you can transform your global (multi-region) consumer and enterprise applications into robust, high-performance personalized modern applications, APIs, and content that reaches a global audience with Azure.

#### Business scenarios

* Low latency: Ensure requests are sent to the lowest latency backends.
* Priority: Support primary and secondary backends.
* Weighted: Distribute traffic by using weight coefficients.
* Affinity: Ensure requests from the same end user are sent to the same backend.
* Support WAF and CDN integration for HTTP(S) traffic.
* Support for content delivery services.

Tip

Learn more with the [Introduction to Azure Front Door](/en-us/training/modules/intro-to-azure-front-door/) training module.

### Azure Traffic Manager

[Azure Traffic Manager](/en-us/azure/traffic-manager/traffic-manager-overview) is a DNS-based traffic load balancer that enables you to distribute traffic optimally to services across global Azure regions, while providing high availability and responsiveness. Traffic Manager provides a range of traffic-routing methods to distribute traffic such as priority, weighted, performance, geographic, multi-value, and subnet.

#### Business scenarios

* Increase application availability.
* Improve application performance.
* Combine hybrid applications.
* Distribute traffic for complex deployments.

### Azure Load Balancer

[Azure Load Balancer](/en-us/azure/load-balancer/load-balancer-overview) provides high-performance, low-latency Layer 4 load-balancing for all UDP and TCP protocols.

#### Business scenarios

* Manage inbound and outbound connections.
* Configure public and internal load-balanced endpoints.
* Manage service availability by mapping inbound connections to back-end pool destinations (via TCP and HTTP health-probe rules).

Tip

Learn more with the [Introduction to Azure Load Balancer](/en-us/training/modules/intro-to-azure-load-balancer/) training module.

### Azure Application Gateway

[Azure Application Gateway](/en-us/azure/application-gateway/overview) is a web traffic load balancer that enables you to manage traffic to your web applications. Application Gateway is an Application Delivery Controller (ADC) as a service, offering various layer 7 load-balancing capabilities for your applications. There are two primary methods of routing traffic: path-based routing and multiple-site routing.

#### Business scenarios

* Path-based routing: Send requests with different URL paths to a different pool of back-end servers.
* Multiple-site routing: Support tenants with virtual machines or other resources that host a web application.

Tip

Learn more with the [Introduction to Azure Application Gateway](/en-us/training/modules/intro-to-azure-application-gateway/) training module.

## Check your knowledge

1.

Which Azure service is a DNS-based traffic load balancer that enables you to distribute traffic to services across global regions?

Azure Application Gateway

Front Door

Traffic Manager

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/4): Design network solutions

### Unit (8/10): Design for application protection services

[Read in English](#)

# Design for application protection services

Azure offers several networking services to help protect your network resources. You can protect your applications by using one service or a combination of services. In this unit, we examine Azure DDoS Protection, Azure Firewall, Private Link, Web Application Firewall, and Virtual Network security groups. This diagram illustrates network defense in depth in the private cloud.

[![Diagram showing the network elements at different protection levels.](https://learn.microsoft.com/en-us/training/wwl-azure/design-network-solutions/media/network-defense-in-depth-private.png)](../../wwl-azure/design-network-solutions/media/network-defense-in-depth-private-highres.png#lightbox)

### Azure DDoS Protection (distributed denial of service protection)

[Azure DDoS Protection](/en-us/azure/ddos-protection/manage-ddos-protection) provides countermeasures against the most sophisticated DDoS threats. The service provides enhanced DDoS mitigation capabilities for your application and resources deployed in your virtual networks. Additionally, customers who use Azure DDoS Protection have access to DDoS Rapid Response support to engage DDoS experts during an active attack.

#### Business scenarios

* Implement always-on traffic monitoring, adaptive tuning, and mitigation scale.
* Access multi-layered protection, including attack analytics, metrics, and alerting.
* Receive support from the DDoS rapid response team.

### Azure Private Link

[Azure Private Link](/en-us/azure/private-link/private-link-overview) enables you to access Azure PaaS services (such as Azure Storage and SQL Database) and Azure hosted customer-owned/partner services over a private endpoint in your virtual network. Traffic between your virtual network and the service travels the Microsoft backbone network. Exposing your service to the public internet is no longer necessary. You can create your own private link service in your virtual network and deliver it to your customers. Private Link is used to access PaaS services, such as Azure Storage, Azure SQL, App Services, and more.

#### Business scenarios

* Enable private connectivity to services on Azure.
* Integrate with on-premises and peered networks.
* Restrict traffic to the Microsoft network with no public internet access.

Tip

Learn more with the [Introduction to Azure Private Link](/en-us/training/modules/introduction-azure-private-link/) training module.

### Azure Firewall

Azure Firewall is a managed, cloud-based network security service that protects your Azure Virtual Network resources. It's a fully stateful firewall as a service with built-in high availability and unrestricted cloud scalability. Azure Firewall uses a static public IP address for your virtual network resources, which allows outside firewalls to identify traffic originating from your virtual network. Azure Firewall provides inbound protection for non-HTTP/S protocols (such as RDP, SSH, and FTP), outbound network-level protection for all ports and protocols, and application-level protection for outbound HTTP/S.

#### Business scenarios

* Implement centralized creation, enforcement, and logging of application and network connectivity policies.
* Apply connectivity policies across subscriptions and virtual networks.
* To restrict access to your virtual machine management ports, combine Azure Firewall rules with just in time (JIT) access.

Tip

Learn more with the [Introduction to Azure Firewall](/en-us/training/modules/introduction-azure-firewall/) training module.

### Azure Web Application Firewall

[Azure Web Application Firewall (WAF)](/en-us/azure/web-application-firewall/overview) provides protection to your web applications from common web exploits and vulnerabilities such as SQL injection, and cross-site scripting. Web Application Firewall provides out of box protection from OWASP top 10 vulnerabilities via managed rules. Configure customer-managed rules for extra protection based on source IP range and request attributes (headers, cookies, form data fields, query string parameters). Preventing similar attacks in your application code can be challenging. The process can require rigorous maintenance, patching, and monitoring at multiple layers of the application topology. A centralized web application firewall helps to simplify security management. A web application firewall gives application administrators better assurance of protection against threats and intrusions.

#### Business scenarios

* React faster to security threats by centrally patching known vulnerabilities instead of securing individual web apps.
* Deploy Web Application Firewall with Application Gateway, Front Door, and Content Delivery Network.

Tip

Learn more with the [Introduction to Azure Web Application Firewall](/en-us/training/modules/introduction-azure-web-application-firewall/) training module.

### Azure virtual network security groups

You can filter network traffic to and from Azure resources in an Azure virtual network with [Azure network security group (NSGs)](/en-us/azure/virtual-network/network-security-groups-overview). You can use a network virtual appliance (NVA) such as Azure Firewall or firewalls from other vendors.

An NSG contains a list of access control list (ACL) rules that allow or deny network traffic to subnets, network interface cards (NICs), or both. NSGs can be associated with either subnets or individual NICs connected to a subnet. When an NSG is associated with a subnet, the ACL rules apply to all the virtual machines in that subnet.

NSGs contain two sets of rules: inbound and outbound. The priority for a rule must be unique within each set. Each rule has properties of protocol, source and destination port ranges, address prefixes, direction of traffic, priority, and access type. All NSGs contain a set of default rules. The default rules can't be deleted, but because they're assigned the lowest priority, you can override them with custom rules.

#### Business scenarios

* Control how Azure routes traffic from subnets.
* Limit the users in an organization who can work with resources in virtual networks.
* Restrict traffic to an individual NIC by associating an NSG directly to a NIC.
* Combine NSGs with JIT access to restrict access to your virtual machine management ports.

## Check your knowledge

1.

Which Azure product/feature would you use to filter network traffic to and from Azure resources in an Azure virtual network?

Network Security Group

Private Link

Web Application Firewall

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/4): Design network solutions

### Unit (9/10): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders has several requirements to meet for their production network environment. It's important that you select the right networking solutions to meet all of the requirements.

* **Non-internet facing web app**. The company needs to load balance incoming traffic to their web application, but the app can't be internet facing.
* **Network security**. You need to filter HTTP(S) traffic from Azure to on-premises, and filter traffic outbound to the internet.
* **Network architecture**. The Network team intends to deploy resources across several Azure regions. The configuration requires global connectivity between Azure virtual networks in these Azure regions and multiple on-premises locations. The company requires centralized management of the networks and connections.

### Answer the following questions

Choose the best response for each question.

1.

What solution would you recommend for the load-balancing requirements?

Azure Front Door

Azure Application Gateway

Azure Load Balancer

2.

Which security solution is necessary to filter the traffic as indicated?

Azure Web Application Firewall on Azure Application Gateway

Azure Bastion

Azure Firewall

3.

What network topology is recommended based on the architecture requirement?

Azure Virtual WAN network topology

Traditional network topology

Single isolated virtual network

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/4): Design network solutions

### Unit (10/10): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to evaluate and design an effective AI-ready network architecture solution based on workload requirements. You reviewed features and benefits of several Azure Services, including Azure Bastion, Web Application Firewall, Front Door, and Virtual WAN. You explored how to design a solution for on-premises connectivity to Azure Virtual Networks and Azure network connectivity services. You discovered how to create a solution for application delivery services and protection services.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* What Azure products are available to connect on-premises resources to the cloud? What are the advantages, disadvantages, and usage cases for each product?
* What Azure network traffic services are available for regional and global load balancing? Provide a decision tree to help me decide between the different load balancing solutions.
* List the top 10 best practices for optimizing network performance in Azure. How do I know if my network isn't performing well?

## Learn more with Azure documentation

* Review [best practices to set up networking for workloads migrated to Azure](/en-us/azure/cloud-adoption-framework/migrate/azure-best-practices/migrate-best-practices-networking).

---


## Module (4/4): Design migrations

> **Context**: Module (4/4): Design migrations

### Unit (1/10): Introduction

[Read in English](#)

# Introduction

Azure Architects need to design and recommend migration solutions. They need to assess configuration and management requirements for virtual machine, database, and application workloads to design suitable migration strategies for on-premises workloads.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-migrations/media/tailwind-traders-logo.png)

Tailwind Traders is a fictitious home improvement retailer that operates retail hardware stores across the globe and online. The company currently manages on-premises datacenters to host their retail website. These datacenters also store all the data and streaming video for the company applications.

The IT department is currently responsible for all management tasks for the company's computing hardware and software. The team handles the procurement process to buy new hardware, installs and configures software, and deploys everything throughout the datacenter. These management responsibilities create some obstacles for delivering applications to Tailwind Traders' users and customers in a timely fashion. You're tasked with reviewing available migration options. You need to determine the appropriate options to support the planned migrations for workloads on virtual machines, databases, and applications.

## Learning objectives

In this module, you learn how to:

* Evaluate migration with the Microsoft Cloud Adoption Framework for Azure.
* Describe the Azure Migration and Modernization Program (Azure Migration Framework).
* Assess your on-premises workloads.
* Select a migration tool.
* Migrate your databases.
* Select an online storage migration tool.
* Migrate offline data.

## Skills measured

The content in the module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design infrastructure solutions

* Design migrations

  + Evaluate a migration solution that uses the Microsoft Cloud Adoption Framework for Azure.
  + Evaluate on-premises servers, data, and applications for migration.
  + Recommend a solution for migrating workloads to infrastructure as a service (IaaS) and platform as a service (PaaS).
  + Recommend a solution for migrating databases.
  + Recommend a solution for migrating unstructured data.

## Prerequisites

* Conceptual knowledge of migrating compute, database, and storage workloads.
* Working experience with planning migrations, assessing workloads, determining migration requirements, and deploying workloads.

---

> **Context**: Module (4/4): Design migrations

### Unit (2/10): Evaluate migration with the Cloud Adoption Framework

[Read in English](#)

# Evaluate migration with the Cloud Adoption Framework

The Microsoft Cloud Adoption Framework for Azure provides recommendations, best practice guidance, documentation, and tools to help you drive adoption of Azure in your organization. The Cloud Adoption Framework supports methodologies for defining your strategy, planning and preparing for your migration, and establishing organizational structure to align your teams and roles. You can migrate and modernize existing workloads and develop new cloud-native or hybrid solutions. You can employ Cloud Adoption Framework tools to govern your environment and workloads and manage operations for cloud and hybrid solutions.

This diagram illustrates Cloud Adoption Framework methodologies within a cloud adoption lifecycle.

![Diagram that shows Cloud Adoption Framework methodologies, including strategy, plan, ready, adopt, govern, and manage.](https://learn.microsoft.com/en-us/training/wwl-azure/design-migrations/media/cloud-adoption-framework.png)

### Things to know about cloud adoption and migration

Tailwind Traders shouldn't undertake cloud adoption without considerable planning. Proceeding with caution is especially recommended for the migrate phase in the cloud adoption lifecycle. To prepare for migration, review the following documentation:

* [Azure migration guide overview](/en-us/azure/cloud-adoption-framework/migrate/azure-migration-guide?azure-portal=true). Review the Azure migration guide to learn about Azure native tools and a relevant approach to migration.
* [The One Migrate approach to migrating the IT portfolio](/en-us/azure/cloud-adoption-framework/scenarios?azure-portal=true). Examine the scenarios captured in the migrate methodology. The examples demonstrate the same set of consistent guidelines and processes for migrating both Microsoft and third-party technologies.
* [The Cloud Adoption Framework migration model](/en-us/azure/cloud-adoption-framework/migrate/migration-considerations?azure-portal=true). Explore this document to understand migration and why the process can be an intensive activity. As you increase your migration effort, review these process improvements to help optimize aspects of your migration.

### Things to consider when implementing migration adoption

The migration adoption process for Tailwind Traders should consist of three phases or *efforts* for each workload: *Assess*, *Deploy*, and *Release*. The following table and illustration summarize the migration adoption efforts.

| Effort | Description |
| --- | --- |
| *Assess* | Assess your workloads to determine costs, modernization, and required deployment tools. |
| *Deploy* | After you assess your workloads, the existing workload functionality is replicated (or improved) in the cloud. |
| *Release* | After your workloads are deployed (replicated) to the cloud, you can test, optimize, and document your migrated workloads. When you're ready, you can release the workloads to your users. During the *Release* effort, be sure to hand off the workloads to governance, operations management, and security teams for ongoing support of the workloads. |

![Diagram of migration adoption efforts for workloads, including assess, deploy, and release.](https://learn.microsoft.com/en-us/training/wwl-azure/design-migrations/media/migrate-methodology.png)

---

> **Context**: Module (4/4): Design migrations

### Unit (3/10): Describe the Azure migration framework

[Read in English](#)

# Describe the Azure migration framework

Before you can start migrating Tailwind Traders on-premises workloads to Azure, you should consider creating a migration plan. The plan should identify the workloads to migrate, and the appropriate service or tools to use during the migration. Ideally, your plan should also include details about how to optimize the migrated services.

The Azure migration framework can help you develop your plan and work through your migration. The framework consists of four stages: *Assess*, *Migrate*, *Optimize*, and *Monitor*.

### Stage 1: Assess your on-premises environment

In the first stage, you assess the current on-premises environment:

* Identify your apps, and their related servers, services, and data, that's within scope for migration.
* Start to involve stakeholders, such as the IT department and relevant business groups.
* Create a full inventory and dependency map of your servers, services, and apps that you're planning to migrate.
* Estimate your cost savings by using the Azure Total Cost of Ownership Calculator (TCO).
* Identify appropriate tools and services you can use to perform the four stages.

#### Migration strategy patterns

There are four broad strategy patterns for migrating workloads to the cloud: rehost, refactor, rearchitect, and rebuild. The strategy you adopt depends on your business drivers and migration goals. You might consider adopting multiple patterns. You could choose to rehost simple apps or apps that aren't critical to your business, but rearchitect apps that are more complex and business critical.

* **Rehost**: Rehost is often referred to as a *lift and shift migration*. This strategy doesn't require code changes, and allows you to migrate your existing workloads to Azure quickly. Each workload is migrated as is, without the risk and cost associated with code changes.
* **Refactor**: Refactor is often referred to as *repackaging*. Refactoring requires minimal changes to apps so they can connect to Azure platform as a service (PaaS) and use cloud offerings. You can migrate existing apps to Azure App Service or Azure Kubernetes Service (AKS). Or, you could refactor relational and nonrelational databases into other options. Refactor into Azure SQL Managed Instance, Azure Database for MySQL, Azure Database for PostgreSQL, and Azure Cosmos DB (if your app can easily be repackaged to work in Azure).
* **Rearchitect**: Rearchitecting for migration focuses on modifying and extending app functionality and the code base to optimize the app architecture for cloud scalability. You can break down a monolithic application into a group of microservices that work together and scale easily. Or, you could rearchitect relational and nonrelational databases to a fully managed database solution. Rearchitect to Azure SQL Managed Instance, Azure Database for MySQL, Azure Database for PostgreSQL, and Azure Cosmos DB.
* **Rebuild**: Rebuild takes things a step further by completely rebuilding an app by using Azure cloud technologies. You can build green-field apps with cloud-native technologies such as Azure Functions, Azure AI, Azure SQL Managed Instance, and Azure Cosmos DB.

The following table lists scenarios for working with the four patterns.

| Rehost | Refactor | Rearchitect | Rebuild |
| --- | --- | --- | --- |
| *Move workloads quickly to the cloud*    *Move a workload without modifying it*    *For apps designed to take advantage of Azure IaaS scalability after migration*    *When workloads are important to your business, but you don't need immediate changes to app capabilities* | *Apply innovative DevOps practices provided by Azure*    *Implement a DevOps container strategy for workloads*    *Support portability of your existing code base and available development skills* | *Your apps need major revisions to incorporate new capabilities*    *Your apps need major revisions to work effectively on a cloud platform*    *Use existing application investments*    *Meet scalability requirements*    *Apply innovative DevOps practices*    *Minimize use of virtual machines* | *Rapid development*    *Support existing apps with limited functionality and lifespan*    *Expedite business innovation by using DevOps practices*    *Rebuild with new cloud-native technologies like Azure Blockchain*    *Rebuild legacy applications as "no code apps" or "low apps" in the cloud* |

### Stage 2: Migrate your workloads

After you complete the assessment, you can begin the process of migrating your targeted apps and their related services and data. The migration stage typically consists of the following efforts:

* **Deploy cloud infrastructure targets**. Before you can migrate Tailwind Traders workloads, you need to create the required cloud infrastructure targets. Depending on the tools you use to perform the migration, you might need to create the required Azure resources before you begin the migration. Some tools, such as Azure Migrate and Azure Database Migration Service can create the target Azure resources for you.
* **Migrate workloads**. It's a good idea to pilot your workload migration, and to choose a noncritical app for the pilot. This approach enables you to become familiar with tools, gain experience with processes and procedures, and reduce risk when migrating large or complex workloads.
* **Decommission on-premises infrastructure**: After you're satisfied that your source apps and databases are migrated successfully, you need to decommission the source workloads. Consider retaining the source workload backups and archived data. This data might prove useful as it provides a historical archive. You can store these backups and archives in Azure Blob Storage.

### Stage 3: Optimize your migrated workloads

For the optimization stage, there are three main efforts to focus on for your planning:

* Analyze migration costs for your workloads.
* Review recommendations for reducing your costs.
* Identify options for improving your workload performance.

You can use Microsoft Cost Management in the Azure portal to analyze your workload costs. This tool is available for the Azure resource group that contains your migrated workloads. You can locate the tool in the **Costs analysis** > **Cost Management** section. The following screenshot shows cost analysis for the last billable period for the `ContosoResourceGroup` resource group. The results display the costs according to service name, region, and resource. You can customize the display results to meet your needs.

![Screenshot that shows a cost analysis example with estimated costs in the Azure portal.](https://learn.microsoft.com/en-us/training/wwl-azure/design-migrations/media/cost-analysis.png)

To help reduce your costs, you can use the Azure Advisor features by choosing **Advisor recommendations**. After you analyze your current costs and review the recommendations, you can determine your options for improving your workload performance.

### Stage 4: Monitor your workloads

You can use Azure Monitor to capture health and performance information from your Azure virtual machines. Azure Monitor works on machines running Linux or Windows. It is easy to set up alerting and reporting. You can set up alerts based on a range of data sources:

* Specific metric values like CPU usage.
* Specific text in log files.
* Health metrics.
* Autoscale metrics.

---

> **Context**: Module (4/4): Design migrations

### Unit (4/10): Assess your on-premises workloads

[Read in English](#)

# Assess your on-premises workloads

Before you begin the migration project at Tailwind Traders, we need to review the tools, procedures, and services that Azure offers to support your migration process.

### Things to know about migration tools and services

There are a range of tools and services that can help you plan and complete the four stages of your migration. Most migrations require several procedures and services. For some migrations, you might need only one or two services or tools.

| Service or tool | Stage | Description |
| --- | --- | --- |
| **Azure Migrate** | *Assess* & *Migrate* | Azure Migrate performs assessment and migration to Azure of virtual machines (Hyper-V and VMware), cloud-based virtual machines, physical servers, databases, data, virtual desktop infrastructure, and web applications. |
| **Database Migration Service** | *Assess* & *Migrate* | The Azure Database Migration Service performs assessment and migration for several different databases, not just Azure SQL Database. |
| **Data Migration tool** | *Migrate* | The Azure Cosmos DB Data Migration tool migrates your existing databases to Azure Cosmos DB. |
| **Microsoft Cost Management** | *Optimize* | Microsoft Cost Management helps you monitor, optimize, and control your ongoing Azure costs. |
| **Advisor** | *Monitor* | Azure Advisor helps optimize your Azure resources for reliability, performance, cost, security, and operational excellence. |
| **Monitor** | *Monitor* | Azure Monitor collects monitoring data from both on-premises and Azure resources that help you analyze data, set up alerts, and identify problems. |
| **Microsoft Sentinel** | *Monitor* | Microsoft Sentinel provides intelligent security analytics for your applications that enable you to collect, detect, investigate, and respond to incidents. |

## Azure Migrate

Azure Migrate lets you perform an agentless environment discovery or use agents to perform a dependency analysis. You can access Azure Migrate features in the Azure portal to help assess your current on-premises workloads. Azure Migrate makes recommendations for the size of virtual machine you need to create. You can identify estimated costs for the resources those machines consume, so the management team can set the budget.

Azure Migrate helps with performance-based sizing calculations (virtual machine sizing, compute/storage) for the machines to migrate and estimates the ongoing cost of running these machines in Azure. Azure Migrate can assess both Hyper-V and VMware-based virtual machines, and also physical servers.

Azure Migrate also supports the visualization of dependencies for those machines. It helps you create groups of machines that can be assessed together and ultimately migrated to Azure at the same time.

### Things to know about Server Assessment

Azure Migrate includes several assessment tools to help you prepare for your migration. To perform an agentless discovery, you use the Azure Migrate Server Assessment tool.

Server Assessment guides you through downloading a lightweight collector appliance. The appliance carries out the discovery of systems in your environment. The tool uses data collected by the appliance to identify data about virtual machine cores, memory, disk sizes, and network adapters. Where applicable, the collector also gathers performance data like CPU and memory usage, disk IOPS, disk throughput, and network output.

After data collection is complete, the data is pushed to your Azure Migrate project. In the Azure portal, you can view the discovered systems and download a report. The full process for assessing a server can be visualized as follows:

1. Download and configure the appliance.
2. Start discovery.
3. Create an assessment.
4. Review the assessment.

![Flowchart that shows how to do server assessment with the Azure Migrate Server Assessment tool.](https://learn.microsoft.com/en-us/training/wwl-azure/design-migrations/media/migrate-discovery.png)

We examine Azure Migrate in more detail in the next unit.

---

> **Context**: Module (4/4): Design migrations

### Unit (5/10): Select a migration tool

[Read in English](#)

# Select a migration tool

After you assess Tailwind Traders on-premises workloads, you can begin to consider how to migrate those workloads to Azure. There are several tools in Azure Migrate for migrating your workloads, depending on your specific requirements. In this unit, we take a closer look at Azure Migrate and also explore Azure Resource Mover.

## Azure Migrate

As we reviewed in the previous unit, Azure Migrate is a set of features located in a centralized hub that you can use to assess and migrate different workloads to Azure. You can use Azure Migrate to perform the migration of workloads, including applications and virtual machines. Workloads that can be migrated to Microsoft Azure include on-premises servers, infrastructure, applications, and data.

![Screenshot that shows Azure Migrate: Discovery and assessment tools.](https://learn.microsoft.com/en-us/training/wwl-azure/design-migrations/media/discover-assess.png)

### Things to know about Azure Migrate

Azure Migrate includes the following components to support the migration process:

* **Unified migration platform**: Azure Migrate provides a single portal where you can perform migration to Azure and track the migration status.
* **Assessment and migration tools**: Azure Migrate supplies several assessment and migration tools, including Server Assessment, Server Migration, and other independent software vendor (ISV) tools.
* **Assessment and migration features for different workloads**: Azure Migrate hub supports several different workloads for migration:

  + Servers: On-premises servers are assessed and migrated to Azure virtual machines. Migration is available for both Linux and Windows servers.
  + Databases: On-premises databases are assessed and migrated to Azure SQL Database or to an Azure SQL Managed Instance.
  + Web applications: On-premises web applications are assessed and migrated to Azure App Service by using Azure App Service Migration Assistant.
  + Virtual desktops: On-premises virtual desktop infrastructure (VDI) is assessed and migrated to Azure Virtual Desktop.
  + Data: Large volumes of data are migrated to Azure by using Azure Data Box products.
* **Azure Migrate hub tools**: The Azure Migrate hub provides access to many migration tools.

  | Tool | Usage |
  | --- | --- |
  | Azure Migrate: Discovery and assessment: Server Assessment | Discover and assess servers including SQL and web apps |
  | Azure Migrate: Server Migration | Migrate servers |
  | App Service Migration Assistant | Migrate .NET web apps from Windows OS to App Service |
  | SQL Server Data Migration Assistant (DMA) | Assess SQL Server databases for migration to Azure SQL Database, Azure SQL Managed Instance, or Azure virtual machines running SQL Server |
  | Azure Database Migration Service | Migrate on-premises databases to Azure virtual machines running SQL Server, Azure SQL Database, or SQL Managed Instances |
  | Web app migration assistant | Assess on-premises web apps and migrate them to Azure |
  | Azure Data Box | Migrate offline data |

## Azure Resource Mover

Azure Resource Mover is a tool that helps move your Azure resources between subscriptions, resource groups, and regions. Azure Resource Mover provides the following advantages:

* A single location for moving resources.
* Simplicity and speed in moving resources.
* A consistent interface and procedure for moving different types of Azure resources.
* A way to identify dependencies across resources that you want to move.
* Automatic clean-up of resources in the source region.
* The ability to test a move operation before you commit it.

### Things to consider when migrating with Azure Resource Mover

You can use Azure Resource Mover in two ways:

* **Before you migrate**, to organize your resources.
* **After you migrate**, to optimize your resource organization.

Tip

After you migrate your workloads to Azure, consider using Azure Resource Mover to move any of your recently migrated resources across subscriptions, regions or resource groups.

---

> **Context**: Module (4/4): Design migrations

### Unit (6/10): Migrate your structured data in databases

[Read in English](#)

# Migrate your structured data in databases

Most applications use a database to store the data used by the application. For your Tailwind Traders migration planning, it's important to understand how to migrate databases to Azure to properly support moving data to the cloud. For this process, we examine another component of Azure Migrate, the Azure Database Migration Service.

## Azure Database Migration Service

The [Azure Database Migration Service](/en-us/azure/dms/dms-overview) is part of Azure Migrate. Supported scenarios include:

* Azure SQL Database
* Azure SQL Managed Instance
* Azure SQL VM
* Azure Cosmos DB
* Azure Database for MySQL
* Azure Database for PostgreSQL

### Things to know about the Database Migration Service

Azure Database Migration Service is a fully managed service. The service enables seamless migrations from multiple database sources to Azure data platforms. You can migrate your databases offline or while they're online.

* **Offline migration**: An offline migration requires shutting down the server at the start of the migration. Use online migration if you can't afford application downtime.
* **Online migration**: An online migration uses a continuous synchronization of live data, which allows a cut over to the Azure replica database at any time. Online migration minimizes downtime.

Not all migration scenarios have both offline and online capabilities.

| Migration scenario | Migration mode |
| --- | --- |
| SQL Server to Azure SQL Managed Instance | Online or Offline |
| SQL Server to SQL Server on Azure Virtual Machine | Online or Offline |
| SQL Server to Azure SQL Database | Offline |

### Things to consider when using the Database Migration Service

When selecting a database migration solution, determine which features are important to you.

* Do you need an assessment to identify compatibility issues?
* Do you need a SKU recommendation?
* Do you need to migrate database logins and schemas?
* Do you need to automate the process?
* Do you have a specific product scenario?
* Do you need to integrate with other migration tools?

---

> **Context**: Module (4/4): Design migrations

### Unit (7/10): Select an online storage migration tool for unstructured data

[Read in English](#)

# Select an online storage migration tool for unstructured data

In addition to migrating applications, virtual machines, databases, and other structured data, organizations also need to move unstructured data. This data might be stored in several locations and be liable to frequent changes. As a result, migrating storage that contains unstructured data can be challenging. For your Tailwind Traders migration planning, we examine how to move online on-premises unstructured data with the Azure Storage Mover, and Azure File Sync.

## Azure Storage Mover

[Azure Storage Mover](/en-us/azure/storage-mover/) is a relatively new, fully managed migration service that enables you to migrate your files and folders to Azure Storage while minimizing downtime for your workload.

You can use Storage Mover for different migration scenarios such as lift-and-shift, and for migrations that you have to repeat regularly. Azure Storage Mover also helps maintain oversight and manage the migration of all your globally distributed file shares from a single storage mover resource.

### Things to know about Azure Storage Mover

Azure Storage Mover works on both NFS shares and SMB shares.

![Illustration that shows how the Storage Mover architecture.](https://learn.microsoft.com/en-us/training/wwl-azure/design-migrations/media/storage-mover.png)

* Can migrate SMB 2.x protocol source endpoints. File fidelity is maintained. Fidelity includes file and folder timestamps, ACLs, and file attributes.
* Can migrate NFS 3.x and 4.x source endpoints. The metadata of the source folder is persisted in the custom metadata field of the blob, just as they are with files.

### Things to consider when using Azure Storage Mover

A single storage mover resource can manage migrations for your source shares. The storage mover resource itself doesn't process your files and folders. Rather, you deploy a migration agent near your source share to send your data directly to the selected targets in Azure.

Azure Storage Mover is a hybrid cloud service. Hybrid services have both a cloud service component and an infrastructure component. The service administrator runs the infrastructure component in their corporate environment. For Storage Mover, that hybrid component consists of a migration agent. Agents are virtual machines, deployed to and run on a host near the source storage.

For the initial bulk migration, you can use Azure Data Box and combine it with Azure Storage Mover for online catch-up. Using Azure Data Box conserves significant network bandwidth.

## Azure File Sync

[Azure File Sync](/en-us/azure/storage/file-sync/file-sync-introduction) is a feature of Azure Files. Azure Files is an Azure service that provides the functionality of an on-premises file share with the benefits of a platform as a service (PaaS) cloud service. Although not strictly a migration tool, Azure File Sync can be used to centralize file shares management.

Azure File Sync provides the flexibility, performance, and compatibility of an on-premises file server. You can also use Azure File Sync to cache Azure file shares on Windows Server computers for fast access close to where the data is accessed. You can use any protocol that's available on Windows Server to access your data locally, including SMB, NFS, and FTPS.

### Things to consider when using Azure File Sync

There are several common scenarios for working with Azure File Sync and Azure Files.

| Scenario | Description |
| --- | --- |
| *Replace or supplement on-premises file servers* | Virtually all companies use file servers. Azure Files can completely replace or supplement traditional on-premises file servers or Network Attached Storage (NAS) devices. With Azure file shares and Microsoft Entra Domain Services authentication, you can migrate data to Azure Files and utilize high availability and scalability while minimizing client changes. |
| *Lift and shift (rehome)* | Azure Files makes it easy to lift-and-shift applications that expect a file share to store application or user data to the cloud. |
| *Backup and disaster recovery* | You can use Azure file shares as storage for backups, or for disaster recovery to improve business continuity. You can use Azure file shares to back up your data from existing file servers while preserving configured Windows discretionary access control lists (ACLs). Data stored on Azure file shares is protected from disasters that might affect on-premises locations. |
| *Azure File Sync* | With Azure File Sync, Azure file shares can replicate to Windows Server, either on-premises or in the cloud, for performance and distributed caching of data where it's being used. Consider using Azure File Sync when you want to migrate shared folder content to Azure. This method is especially useful as a means for replacing the Distributed File System on your Windows Servers in your on-premises datacenters. |

Note

Other third-party migration tools are available. Review this [migration comparison table](/en-us/azure/storage/solution-integration/validated-partners/data-management/migration-tools-comparison#overview-comparison).

---

> **Context**: Module (4/4): Design migrations

### Unit (8/10): Migrate offline data

[Read in English](#)

# Migrate offline data

Azure offers several options for migrating data offline. For your migration planning for Tailwind Traders, we examine Azure Import/Export and Azure Data Box.

## Azure Import/Export service

The [Azure Import/Export](/en-us/azure/import-export/storage-import-export-service) service migrates large quantities of data between an on-premises location and an Azure storage account. By using the Import/Export service, you send and receive physical disks that contain your data between your on-premises location and an Azure datacenter. You ship data stored on your own disk drives. These disk drives can be Serial ATA (SATA) hard-disk drives (HDDs) or solid-state drives (SSDs).

### Things to know about the Import/Export service

To use the Azure Import/Export service, you create a job that specifies the data that you want to import or export. You then prepare the disks to use to transfer the data. For an import job, you write your data to these disks and ship them to an Azure datacenter. Microsoft uploads the data for you. For an export job, you prepare a set of blank disks and ship them to an Azure datacenter. Microsoft copies the data to these disks and ships them back to you.

Here are a few more points about working with the Import/Export service:

* You can use the Azure Import/Export service to export data from Azure Blob Storage only.
* You can't export data stored in Azure Files.
* To use the Import/Export service, BitLocker must be enabled on the Windows system.
* You need an active shipping carrier account like FedEx or DHL for shipping drives to an Azure datacenter.
* For exporting, you need a set of disks you can send to an Azure datacenter. The datacenter uses these disks to copy the data from Azure Storage.

### Things to consider when using the Import/Export service

The Azure Import/Export service is ideal for uploading and downloading large amounts of data when the network backbone doesn't have sufficient capacity or reliability to support large-scale transfers. The Import/Export service can be helpful in other scenarios, including:

| Scenario | Description |
| --- | --- |
| *Migration* | Use the Import/Export service to migrate large amounts of data from on-premises to Azure, as a one-time task. |
| *Backup* | You can back up your data on-premises in Azure Storage with the Import/Export service. |
| *Recovery* | With the Import/Export service, you can recover large amounts of data you previously stored in Azure Storage. |
| *Distribution* | The Import/Export service helps you distribute data from Azure Storage to customer sites. |

## Azure Data Box

[Azure Data Box](/en-us/azure/databox/) provides a quick, reliable, and inexpensive method for moving large volumes of data to Azure. By using Data Box, you can send terabytes of data into and out of Azure. The solution is based on a secure storage device shipped to your organization. Your Data Box can include various devices, such as disks, ruggedized server chassis, or mobile disks.

Azure offers several products to fit different scenarios. The configuration process is basically the same across all the products.

After you receive your storage device, you can quickly set it up by using the local web-based management interface. If you're exporting data to Azure, copy the required data to the storage device, and then return it to Azure.

### Things to know about Azure Data Box

Azure Data Box includes the following components:

* **Data Box device**: A physical device that provides primary storage, manages communication with cloud storage, and helps to ensure the security and confidentiality of all data stored on the device. The Data Box device has a usable storage capacity of 80 TB.
* **Data Box service**: An extension of the Azure portal that lets you manage a Data Box device by using a web interface that you can access from different geographical locations. Use the Data Box service to perform daily administration of your Data Box device. The service tasks include how to create and manage orders, view, and manage alerts, and manage shares.
* **Data Box local web-based user interface**: A web-based UI used to configure the device so it can connect to the local network, and then register the device with the Data Box service. You can also use the local web UI to shut down and restart the Data Box device, view copy logs, and contact Microsoft Support to file a service request.

Note

You define your encryption keys for the storage device. The entire process is tracked end-to-end by the Data Box service in the Azure portal.

### Things to consider when using Azure Data Box

Data Box is ideally suited for transferring data sizes larger than 40 TBs. The service is especially useful in scenarios with limited internet connectivity. You could consider using Data Box in the following situations.

| Scenario | Description |
| --- | --- |
| *One time migration* | Use Azure Data Box to migrate a large amount of on-premises data to Azure. Move a media library from offline tapes into Azure to create an online media library. Migrate your virtual machine farm, SQL server, and applications to Azure. Move historical data to Azure for in-depth analysis and reporting by using Azure HDInsight. |
| *Initial bulk transfer* | You can perform an initial bulk transfer with Azure Data Box and follow it with incremental transfers over the network. Move large volumes of historical backup to Azure. After this data is added, you can continue to maintain the archive with incremental data transfers by network to Azure Storage. |
| *Periodic uploads* | Use Azure Data Box to move large volumes of data generated periodically to Azure. Move data generated by sensors from customer connected IoT devices. |

## Compare Azure Import/Export and Azure Data Box

The following table provides a comparison of Azure Import/Export and Azure Data Box. Think about how you can implement these services to support your migration solution for Tailwind Traders.

| Compare | Azure Import/Export | Azure Data Box |
| --- | --- | --- |
| **Form factor** | Internal SATA HDDs or SDDs | Secure, tamper-proof, single hardware appliance |
| **Microsoft manages shipping logistics** | No | Yes |
| **Integrates with partner products** | No | Yes |
| **Custom appliance** | No | Yes |

Tip

If you want to import or export more moderate volumes of data to and from Azure Blob Storage, consider using other tools like AzCopy or Azure Storage Explorer.

---

> **Context**: Module (4/4): Design migrations

### Unit (9/10): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders is assessing their migration to Azure. You're asked to make recommendations and provide input to meet the system requirements.

* **Large data transfers.** Large amounts of data need to be transferred between on-premises storage and an Azure storage account. There's a concern the transfer might monopolize network bandwidth. The executive committee requests an approach where Microsoft handles the shipping and logistics.
* **Estimate migration costs.** The CTO is interested in monthly running costs in Azure. You need to provide an estimate comparison of Azure costs to on-premises costs.
* **Identify on-premises applications.** The IT department needs a way to discover on-premises components that require migration.

### Answer the following questions

Choose the best response for each question.

1.

Which product satisfies the large data transfer requirement?

Azure Import/Export service

Azure Data Box

Azure Migrate

2.

What product would you recommend to estimate monthly costs before the migration?

Microsoft Cost Management

Azure Advisor

Azure TCO Calculator

3.

Which product is ideal for identifying on-premises components?

Service Map

Azure Resource Mover

Azure Storage Mover

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (4/4): Design migrations

### Unit (10/10): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to evaluate migration options for different workloads, including virtual machines, databases, and applications. You compared features and use case scenarios for various migration tools. You explored how to migrate both on-premises workloads and offline data. You reviewed how to complete a migration with the Microsoft Cloud Adoption Framework for Azure and the Azure Migration and Modernization Program.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* Describe the process for migrating applications to Azure. What are the basic steps?
* Compare and contrast the different options to migrate SQL databases to Azure.
* Compare and contrast the different options to migrate unstructured data to Azure.

## Learn more with Azure documentation

* Peruse [Azure Migrate documentation](/en-us/azure/migrate/migrate-overview?azure-portal=true).
* Explore [the Service Map solution in Azure](/en-us/azure/azure-monitor/insights/service-map?azure-portal=true).
* Estimate costs [with the Total Cost of Ownership (TCO) calculator](https://azure.microsoft.com/pricing/tco/calculator?azure-portal=true).
* Read about [the Azure Database Migration Service](/en-us/azure/dms/dms-overview?azure-portal=true).
* Migrate [your data to Azure Cosmos DB with the Data Migration tool](/en-us/azure/cosmos-db/import-data?azure-portal=true).
* Migrate [a server with the Azure Storage Migration Service](/en-us/windows-server/storage/storage-migration-service/migrate-data?azure-portal=true).
* Read about [the Microsoft Cloud Adoption Framework for Azure](/en-us/azure/cloud-adoption-framework/overview?azure-portal=true).
* Get started [with the Cloud Adoption Framework](/en-us/azure/cloud-adoption-framework/get-started?azure-portal=true).

## Learn more with self-paced training

* Design [your migration to Azure](/en-us/training/modules/design-your-migration-to-azure/).
* Accelerate [your migration journey to Azure](/en-us/training/modules/accelerate-azure-migration-journey/).
* Complete a module about [applications and infrastructure migration and modernization](/en-us/training/modules/app-and-infra-migration-and-modernization/).
* Use [Storage Migration Services to migrate file servers to Azure](/en-us/training/modules/implement-hybrid-file-server-infrastructure?azure-portal=true).
* Migrate [SQL workloads to Azure SQL Databases](/en-us/training/modules/migrate-sql-workloads-azure-sql-databases/).
* Prepare [on-premises workloads for migration to Azure](/en-us/training/modules/prepare-onpremises-workloads-migration-azure/).
* Migrate [on-premises workloads to Azure](/en-us/training/modules/migrate-on-premises-workloads-azure/).
* Set up [Azure Migrate for server migration](/en-us/training/modules/m365-azure-migrate-set-up/).

---

