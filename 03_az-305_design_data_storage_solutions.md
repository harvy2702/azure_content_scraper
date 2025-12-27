# Learning Path: AZ-305: Design data storage solutions

Source: https://learn.microsoft.com/en-us/training/paths/design-data-storage-solutions/

## Table of Contents

- [Module (1/3): Design a data storage solution for non-relational data](#module-13-design-a-data-storage-solution-for-non-relational-data)
  - [Unit (1/10): Introduction](#unit-110-introduction)
  - [Unit (2/10): Design for data storage](#unit-210-design-for-data-storage)
  - [Unit (3/10): Design for Azure storage accounts](#unit-310-design-for-azure-storage-accounts)
  - [Unit (4/10): Design for data redundancy](#unit-410-design-for-data-redundancy)
  - [Unit (5/10): Design for Azure Blob Storage](#unit-510-design-for-azure-blob-storage)
  - [Unit (6/10): Design for Azure Files](#unit-610-design-for-azure-files)
  - [Unit (7/10): Design for Azure managed disks](#unit-710-design-for-azure-managed-disks)
  - [Unit (8/10): Design for storage security](#unit-810-design-for-storage-security)
  - [Unit (9/10): Module assessment](#unit-910-module-assessment)
  - [Unit (10/10): Summary and resources](#unit-1010-summary-and-resources)
- [Module (2/3): Design a data storage solution for relational data](#module-23-design-a-data-storage-solution-for-relational-data)
  - [Unit (1/10): Introduction](#unit-110-introduction)
  - [Unit (2/10): Design for Azure SQL Database](#unit-210-design-for-azure-sql-database)
  - [Unit (3/10): Design for Azure SQL Managed Instance](#unit-310-design-for-azure-sql-managed-instance)
  - [Unit (4/10): Design for SQL Server on Azure Virtual Machines](#unit-410-design-for-sql-server-on-azure-virtual-machines)
  - [Unit (5/10): Recommend a solution for database scalability](#unit-510-recommend-a-solution-for-database-scalability)
  - [Unit (6/10): Recommend a solution for database availability](#unit-610-recommend-a-solution-for-database-availability)
  - [Unit (7/10): Design security for data at rest, data in motion, and data in use](#unit-710-design-security-for-data-at-rest-data-in-motion-and-data-in-use)
  - [Unit (8/10): Design for Azure Cosmos DB and Table Storage](#unit-810-design-for-azure-cosmos-db-and-table-storage)
  - [Unit (9/10): Module assessment](#unit-910-module-assessment)
  - [Unit (10/10): Summary and resources](#unit-1010-summary-and-resources)
- [Module (3/3): Design data integration](#module-33-design-data-integration)
  - [Unit (1/9): Introduction](#unit-19-introduction)
  - [Unit (2/9): Design a data integration solution with Azure Data Factory](#unit-29-design-a-data-integration-solution-with-azure-data-factory)
  - [Unit (3/9): Design a data integration solution with Azure Data Lake](#unit-39-design-a-data-integration-solution-with-azure-data-lake)
  - [Unit (4/9): Design a data integration and analytic solution with Azure Databricks](#unit-49-design-a-data-integration-and-analytic-solution-with-azure-databricks)
  - [Unit (5/9): Design a data integration and analytic solution with Azure Synapse Analytics](#unit-59-design-a-data-integration-and-analytic-solution-with-azure-synapse-analytics)
  - [Unit (6/9): Design strategies for hot, warm, and cold data paths](#unit-69-design-strategies-for-hot-warm-and-cold-data-paths)
  - [Unit (7/9): Design an Azure Stream Analytics solution for data analysis](#unit-79-design-an-azure-stream-analytics-solution-for-data-analysis)
  - [Unit (8/9): Module assessment](#unit-89-module-assessment)
  - [Unit (9/9): Summary and resources](#unit-99-summary-and-resources)

---


## Module (1/3): Design a data storage solution for non-relational data

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (1/10): Introduction

[Read in English](#)

# Introduction

Data storage describes how different data is stored and managed in your organization. The type of data storage that you implement is based on the structure of your data and how your data is accessed.

Data can be highly organized like machine configurations and customer invoices. Other data is less structured, such as fax images and engineering white papers. Some data is used only by specific users like system administrators or file owners. And other data is used by all users, including internal employees and external partners.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-non-relational-data/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. The company operates retail hardware stores across the globe and online. As you work through this lesson, suppose you're the CTO for Tailwind Traders. You're investigating storage solutions for unstructured data. You're interested in how storage accounts can be used with blob, file, and disk storage for unstructured data. You want to implement strong protection for your data storage. The company is seeking a data storage solution that balances features with strong performance and reasonable cost.

### Learning objectives

In this module, you learn how to:

* Design for data storage.
* Design for Azure storage accounts.
* Design for Azure Blob Storage.
* Design for data redundancy.
* Design for Azure Files.
* Design for Azure managed disks.
* Design for storage security.

### Skills measured

The content in this module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design data storage solutions

* Design data storage solutions for semi-structured and unstructured data

  + Recommend a solution for storing semi-structured data.
  + Recommend a solution for storing unstructured data.
  + Recommend a data storage solution to balance features, performance, and costs.
  + Recommend a data solution for protection and durability.

### Prerequisites

* Conceptual knowledge of storage accounts, blobs, files, disks, and data protection.
* Working experience with creating and securing storage systems.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (2/10): Design for data storage

[Read in English](#)

# Design for data storage

The first step in your design for Azure storage is to determine what types of data are required to support the Tailwind Traders organization. In general, data can be classified in three ways: structured, semi-structured, and unstructured. Most organizations need to provide storage options for all data types.

### Things to know about types of data

The following table describes three data types. Consider how these different types are used in your organization.

| Structured | Semi-structured | Unstructured |
| --- | --- | --- |
|  |  |  |
| Structured data is stored in a relational format that has a shared schema. Structured data is often contained in a database table with rows, columns, and keys. | Semi-structured data is less organized. The data fields don't fit neatly into tables, rows, and columns. Semi-structured data contains tags that clarify how the data is organized. The data is defined by using a serialization language. | Unstructured data is the least organized. This data is a mix of information without a clear relationship. The format of unstructured data is referred to as *nonrelational*. |
| - Relational databases, such as medical records, phone books, and financial accounts   - Application data for an e-commerce website | - Hypertext Markup Language (HTML) files   - JavaScript Object Notation (JSON) files   - Extensible Markup Language (XML) files | - Media files like photos, videos, and audio   - Office files, such as Word documents and PowerPoint slides   - Text files like PDF, TXT, and RTF |

Note

In this module, we review storage options for unstructured nonrelational data. You can discover how to work with structured and relational data in the module, [Design a data storage solution for relational data](/en-us/training/modules/design-data-storage-solution-for-relational-data/).

### Things to consider when choosing data storage

Nonrelational data in Azure can be stored in several different data objects. We look at scenarios that implement four storage objects. As you review these options for Tailwind Traders, think about what types of nonrelational data are of most interest to your organization. Consider the storage objects that you might need to implement.

![Flowchart showing nonrelational storage choices.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-non-relational-data/media/storage-decision-tree.png)

* **Consider Azure Blob Storage**. Store vast amounts of unstructured data by using Azure Blob Storage. Blob stands for Binary Large Object. Blob Storage is often used for images and multimedia files.
* **Consider Azure Files**. Provide fully managed file shares in the cloud with Azure Files. This storage data is accessible via the industry standard Server Message Block (SMB) protocol, Network File System (NFS) protocol, and the Azure Files REST API.
* **Consider Azure managed disks**. Support Azure virtual machines by using Azure managed disks. These disks are block-level storage volumes managed by Azure. Managed disks perform like physical disks in an on-premises server, but in a virtual environment.
* **Consider Azure Queue Storage**. Use Azure Queue Storage to store large numbers of messages. Queue Storage is commonly used to create a backlog of work to process asynchronously.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (3/10): Design for Azure storage accounts

[Read in English](#)

# Design for Azure storage accounts

After you determine the data storage requirements for your organization, you need to create storage accounts for Tailwind Traders.

An [Azure storage account](/en-us/azure/storage/common/storage-account-overview?azure-portal=true) groups together all of your Azure Storage services. The storage account provides a unique namespace that's accessible from anywhere (assuming you have the correct permissions) in the world over HTTPS. Data in your storage account is durable and highly available, secure, and massively scalable.

A storage account represents a collection of settings like location, replication strategy, and subscription owner. Organizations often have multiple storage accounts so they can implement different sets of requirements. The following illustration shows two storage accounts in the Tailwind Traders organization that differ only in the data location (region). But, this one difference is enough to require separate storage accounts in the infrastructure.

![Diagram showing storage account considerations like location, compliance, cost, replication, and administration.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-non-relational-data/media/storage-considerations.png)

### Things to know about storage account types

Azure Storage offers several storage account options. Each [storage account](/en-us/azure/storage/common/storage-account-overview?azure-portal=true) supports different features and has its own pricing model. Review the following options and think about what storage accounts are required to support Tailwind Traders applications.

| Storage account | Supported services | Recommended usage |
| --- | --- | --- |
| [**Standard** **general-purpose v2**](/en-us/azure/storage/common/storage-account-upgrade?azure-portal=true) | Blob Storage (including Data Lake Storage), Queue Storage, Table Storage, and Azure Files | Standard storage account for most scenarios, including blobs, file shares, queues, tables, and disks (page blobs). |
| [**Premium** **block blobs**](/en-us/azure/storage/blobs/storage-blob-block-blob-premium/?azure-portal=true) | Blob Storage (including Data Lake Storage) | Premium storage account for block blobs and append blobs. Recommended for applications with high transaction rates. Use Premium block blobs if you work with smaller objects or require consistently low storage latency. This storage is designed to scale with your applications. |
| [**Premium** **file shares**](/en-us/azure/storage/files/storage-how-to-create-file-share?azure-portal=true) | Azure Files | Premium storage account for file shares only. Recommended for enterprise or high-performance scale applications. Use Premium file shares if you require support for both Server Message Block (SMB) and NFS file shares. |
| [**Premium** **page blobs**](/en-us/azure/storage/blobs/storage-blob-pageblob-overview?azure-portal=true) | Page blobs only | Premium high-performance storage account for page blobs only. Page blobs are ideal for storing index-based and sparse data structures, such as operating systems, data disks for virtual machines, and databases. |

### Things to consider when choosing storage accounts

You review Azure storage account options and some scenarios for when to use different types of storage accounts. Take a few minutes to think about the storage accounts in the Tailwind Traders organization. If you're already using storage accounts, explore how well the configuration meets the business scenarios.

* **Consider your storage locations**. Locate data storage close to where it's most frequently used. Does Tailwind Traders have data that's specific to a location? You might need a storage account to best support each location.
* **Consider compliance requirements**. Examine regulatory guidelines for Tailwind Traders business scenarios. Are there guidelines for keeping data in a specific location? Does your company have internal requirements for auditing or storing data? You might require different storage accounts to meet the different requirements.
* **Consider data storage costs**. Factor in data storage costs into your plan for Tailwind Traders. A storage account by itself has no financial cost. But, the settings you choose for the account do influence the cost of services in the account. Geo-redundant storage costs more than locally redundant storage. Premium performance and the hot access tier increase the cost of blobs. Do you need to keep track of expenses or billing by department or project? Are you working with partners where storage costs need to be separated? By creating multiple storage accounts, you can better control the overall costs.
* **Consider replication scenarios**. Configure data storage to support different replication strategies. You could partition your data into critical and noncritical categories. You could place Tailwind Traders critical data into a storage account with geo-redundant storage. You could put Tailwind Traders noncritical data in a different storage account with locally redundant storage.
* **Consider administrative overhead**. Plan for administrative overhead in your Tailwind Traders storage design. Each storage account requires some time and attention from an administrator to create and maintain. Using multiple storage accounts increases the complexity for users who add data to your cloud storage. Users in this role need to understand the purpose of each storage account to ensure they add new data to the correct account.
* **Consider data sensitivity**. Protect sensitive and proprietary Tailwind Traders data in your data storage. You can enable virtual networks for proprietary data and not for public data. This scenario might require separate storage accounts.
* **Consider data isolation**. Segregate regulatory and compliance data, or local policies by using multiple storage accounts for Tailwind Traders. You can separate data in one application from data in another application to ensure data isolation.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (4/10): Design for data redundancy

[Read in English](#)

# Design for data redundancy

Azure Storage always stores multiple copies of your Tailwind Traders data. This redundancy ensures the data is protected from planned and unplanned events. These events can include transient hardware failures, network or power outages, and massive natural disasters. [Storage redundancy](/en-us/azure/storage/common/storage-redundancy?azure-portal=true) ensures your storage account meets its availability and durability targets. This video reviews the data redundancy options.

### Things to know about data redundancy

Review the following characteristics of data redundancy in Azure Storage.

* Redundancy is achieved by replicating data to a primary region.
* When you create a storage account, you select the primary region for the account.
* The primary region supports two replication options: locally redundant storage (LRS) and zone-redundant storage (ZRS).
* Replication can also be done for a secondary region. A secondary region is recommended for applications that require high durability.
* The paired secondary region is determined based on the primary region and can't be changed.
* The secondary region is usually in a geographic location that's distant to the primary region. The distance helps to protect against regional disasters.
* The secondary region supports two replication options: geo-redundant storage (GRS) and geo-zone-redundant storage (GZRS).

#### Redundancy in the primary region

Azure Storage offers two options for how your data is replicated in the primary region: locally redundant storage and zone-redundant storage.

![Diagram of locally redundant storage with three copies in the data center, and zone-redundant storage with three copies in different data centers.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-non-relational-data/media/data-redundancy.png)

* **Locally redundant storage** is the lowest-cost redundancy option, and offers the least durability. LRS protects your data against server rack and drive failures. However, if the data center fails, all replicas of a storage account that use LRS might be lost or unrecoverable.
* **Zone-redundant storage** replicates synchronously across three Azure availability zones in the primary region. With ZRS, your data is still accessible for both read and write operations even if a zone becomes unavailable.

#### Redundancy in a secondary region

For applications that require high durability, you can choose to copy the data in your storage account to a secondary region. Azure Storage offers two options for copying your data to a secondary region: **geo-redundant storage** and **geo-zone-redundant storage**.

![Diagram that shows locally redundant storage and zone-redundant storage replicated to the secondary region.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-non-relational-data/media/geo-redundant-storage.png)

* The primary difference between GRS and GZRS is how data is replicated in the primary region. Within the secondary region, data is always replicated synchronously with LRS.
* If the primary region becomes unavailable, you can choose to fail over to the secondary region. After the failover completes, the secondary region becomes the primary region, and you can again read and write data.
* Data is replicated to the secondary region asynchronously. A failure that affects the primary region might result in data loss if the primary region can't be recovered.
* With GRS or GZRS, the data in the secondary region isn't available for read or write access unless there's a failover to the secondary region. For read access to the secondary region, configure your storage account to use read-access geo-redundant storage (RA-GRS) or read-access geo-zone-redundant storage (RA-GZRS).

### Things to consider when using data redundancy

You review the different options for implementing replication. Data redundancy is accomplished through a primary region and paired secondary region. As you plan the storage accounts and redundancy settings for Tailwind Traders, consider the following factor.

* **Consider primary replication options**. Explore different scenarios for how Tailwind Traders data can be replicated in the primary region. The redundancy options present tradeoffs between lower costs and higher availability. Some business centers can require more data redundancy. Specific departments or regions might work with data that's not sensitive or which doesn't require high durability. You can implement multiple storage accounts with different redundancy to control the overall costs across the organization.
* **Consider locally redundant storage**. Implement LRS for a low cost redundancy solution, but with limited durability. LRS is suited for Tailwind Traders apps that store data that can be easily reconstructed if data loss occurs. LRS is also a good choice for apps that are restricted to replicating data only within a location due to data governance requirements.
* **Consider zone-redundant storage**. Choose ZRS for excellent performance, low latency, and resiliency for your data if it becomes temporarily unavailable. Keep in mind that ZRS by itself might not protect your data against a regional disaster where multiple zones are permanently affected.
* **Consider secondary regions**. For applications requiring high durability, you can choose to additionally copy the data in your storage account to a secondary region that is hundreds of miles away from the primary region. If your storage account is copied to a secondary region, then your data is durable even if a complete regional outage or a disaster in which the primary region isn't recoverable.
* **Consider read access requirements**. Identify Tailwind Traders applications that require read access to the replicated data in the secondary region, if the primary region becomes unavailable for any reason. Configure your storage account with read access to the secondary region. Your applications can seamlessly shift to reading data from the secondary region if the primary region becomes unavailable.

Tip

Continue your learning with the [Describe Azure storage services](/en-us/training/modules/describe-azure-storage-services/) training module.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (5/10): Design for Azure Blob Storage

[Read in English](#)

# Design for Azure Blob Storage

[Azure Blob Storage](/en-us/azure/storage/blobs/storage-blobs-overview) is a cloud-based object storage service offered by Microsoft Azure. Blob storage is designed to store large amounts of unstructured data, such as text, images, documents, videos, and audio files. This video from the Developer course covers the basics of blob storage.

There are two main points to consider in an implementation plan for Azure Blob Storage. First, you need to identify which Azure *blob access tier* satisfies your organization's storage availability, latency, and cost requirements. The second consideration is to decide if you need access to immutable storage.

There are four access options: Hot, Cool, Cold, and Archive access tiers. All four options support availability and latency, but they have differing costs depending on the level of support. All options also support immutable storage, but the storage is implemented differently for the Hot, Cool, and Archive access tiers.

The four access options for Azure Blob Storage offer a range of features and support levels to help you optimize your storage costs.

| Comparison | Hot access tier | Cool access tier | Cold access tier | Archive access tier |
| --- | --- | --- | --- | --- |
| **Availability** | 99.9% | 99% | 99% | 99% |
| **Availability (RA-GRS reads)** | 99.99% | 99.9% | 99.9% | 99.9% |
| **Latency (time to first byte)** | milliseconds | milliseconds | milliseconds | hours |
| **Minimum storage duration** | N/A | 30 days | 90 days | 180 days |

### Things to know about Azure blob access tiers

Think about your data sets, and which access options can satisfy the requirements for Tailwind Traders.

* **Hot tier**. The Hot tier is optimized for frequent reads and writes of objects in the Azure storage account. A good usage case is data that is actively being processed. By default, new storage accounts are created in the Hot tier. This tier has the lowest access costs, but higher storage costs than the Cool and Archive tiers.
* **Cool tier**. The Cool tier is optimized for storing large amounts of infrequently used data. This tier is intended for data that remains in the Cool tier for at least 30 days. A usage case for the Cool tier is short-term backup and disaster recovery datasets and older media content. This content shouldn't be viewed frequently, but it needs to be immediately available. Storing data in the Cool tier is more cost-effective. Accessing data in the Cool tier can be more expensive than accessing data in the Hot tier.
* **Cold tier**. The Cold tier is also optimized for storing large amounts of infrequently used data. This tier is intended for data that can remain in the tier for at least 90 days.
* **Archive tier**. The Archive tier is an offline tier that's optimized for data that can tolerate several hours of retrieval latency. Data must remain in the Archive tier for at least 180 days or be subject to an early deletion charge. Data for the Archive tier includes secondary backups, original raw data, and legally required compliance information. This tier is the most cost-effective option for storing data. Accessing data is more expensive in the Archive tier than accessing data in the other tiers.

### Things to know about Azure Blob immutable storage

[Immutable storage](/en-us/azure/storage/blobs/immutable-storage-overview) for Azure Blob Storage enables users to store business-critical data in a WORM (Write Once, Read Many) state. While in a WORM state, data can't be modified or deleted for a user-specified interval. By configuring immutability policies for blob data, you can protect your data from overwrites and deletes. Policies are applied at the container level and audit logs are available.

![Diagram that shows policies applied at the container level.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-non-relational-data/media/container-policies.png)

Azure Blob Storage supports two forms of immutability policies for implementing immutable storage:

* **[Time-based retention policies](/en-us/azure/storage/blobs/immutable-time-based-retention-policy-overview)** let users set policies to store data for a specified interval. When a time-based retention policy is in place, objects can be created and read, but not modified or deleted. After the retention period expires, objects can be deleted, but not overwritten. The Hot, Cool, and Archive access tiers support immutable storage by using time-retention policies.
* **[Legal hold policies](/en-us/azure/storage/blobs/immutable-legal-hold-overview)** store immutable data until the legal hold is explicitly cleared. When a legal hold is set, objects can be created and read, but not modified or deleted. Premium Blob Storage uses legal holds to support immutable storage.

### Things to consider when implementing Azure Blob Storage

You review the different access options for Azure Blob Storage, and how to use immutable storage. Take a few minutes to determine how you can configure Azure Blob Storage for Tailwind Traders.

* **Consider Blob Storage availability**. Determine the level of availability required for your data. Are there scenarios where offline data is sufficient? The Archive access tier is optimized for data that can remain offline for hours.
* **Consider Blob Storage latency**. Plan for the required time to access the first byte of data in different scenarios. Some work tasks require instant access to data, while others can accommodate some delay. Premium Blob Storage supports single-digit millisecond latency for data, while the Hot and Cool access tiers support latency in milliseconds.
* **Consider Blob Storage costs**. Weigh your options for total cost. Factor in data storage minimum durations, and potential charges for transactions and access. Premium Blob Storage and the Hot access tier have higher overall storage costs, but lower charges for access and transactions. The Cool and Archive access tiers offer lower storage costs, but tend to have higher charges for access and transactions.
* **Consider immutable storage**. Review your business scenarios to identify where you might need immutable storage. Consider the different types immutability policies and which form satisfies your organization's requirements.

Tip

Continue your learning with the [Configure Azure Blob Storage](/en-us/training/modules/configure-blob-storage/) training module.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (6/10): Design for Azure Files

[Read in English](#)

# Design for Azure Files

[Azure Files](/en-us/azure/storage/files/storage-files-introduction) provides fully managed cloud-based file shares that are hosted on Azure. Shared files are accessible by using the industry standard Server Message Block (SMB) protocol, Network File System (NFS) protocol, and the Azure Files REST API. You can mount or connect to an Azure file share at the same time on all the main operating systems. This video compares files storage to blob storage.

### Things to know about Azure Files

Azure Files can be used to add to or replace a company's existing on-premises network attached storage (NAS) devices or file servers. Here are some reasons why your organization might want to use Azure Files:

* Developers can store apps and configuration files in a file share and connect new VMs to the shared files. This action reduces the time to get new machines into production.
* With file shares on Azure, a company doesn't need to buy and deploy expensive redundant hardware and manage software updates. The shares are cross-platform, and you can connect to them from Windows, Linux, or macOS.
* Your file share has all the resilence of the Azure platform, which makes files globally redundant. You also gain options to use the integrated snapshots feature, and set up automatic backups by using Recovery Services vaults.
* All the data is encrypted in transit by using HTTPS and is stored encrypted when at rest.

#### Choose your data access method

To move your company's shared files into Azure Files, you need to analyze your options and make an important decision. How are you going to access and update the files? You could replace your existing Server Message Block (SMB) file shares with their equivalent in Azure Files. Another option is to set up an instance of [Azure File Sync](/en-us/azure/storage/file-sync/file-sync-introduction). If you choose to use Azure File Sync, there's more flexibility on how files are secured and accessed.

Azure file shares can be used in two ways. You can directly mount serverless Azure file shares (SMB) or cache Azure file shares on-premises by using Azure File Sync.

* **Direct mount of Azure file shares**: Because Azure Files provides SMB access, you can mount Azure file shares on-premises or in the cloud. Mounting uses the standard SMB client available in Windows, macOS, and Linux. Because Azure file shares are serverless, deploying for production scenarios doesn't require managing a file server or NAS device. Direct mounting means you don't have to apply software patches or swap out physical disks.
* **Cache Azure file shares on-premises with Azure File Sync**: Azure File Sync lets you centralize your organization's file shares. Azure Files provides the flexibility, performance, and compatibility of an on-premises file server. Azure File Sync transforms an on-premises (or cloud) Windows Server into a quick cache of your Azure file share.

#### Choose your performance level

Because Azure Files stores files in a storage account, you can [choose your performance level](/en-us/azure/storage/files/storage-files-scale-targets). Performance metrics differ between standard and premium storage account levels. Premium accounts offer lower latency and higher IOPS and bandwidth.

Standard performance accounts use HDD to store data. With HDD, the costs are lower but so is the performance. SSD arrays back the premium storage account's performance, which comes with higher costs. Currently, premium accounts can only use file storage accounts with ZRS storage in a limited number of regions.

#### Determine your storage tier

Azure Files offers four tiers of storage. These tiers allow you to tailor your file shares to meet the performance and price requirements for your scenarios.

* **Premium**: File shares use solid-state drives (SSDs) and provide consistent high performance and low latency. Used for the most intensive IO workloads. Suitable workloads include databases, web site hosting, and development environments. Can be used with both Server Message Block (SMB) and Network File System (NFS) protocols.
* **Transaction optimized**: Used for transaction heavy workloads that don't need the latency offered by premium file shares. File shares are offered on the standard storage hardware backed by hard disk drives (HDDs).
* **Hot access tier**: Storage optimized for general purpose file sharing scenarios such as team shares. Offered on standard storage hardware using HDDs.
* **Cool access tier**: Cost-efficient storage optimized for online archive storage scenarios. Offered on storage hardware using HDDs.

### Things to consider when choosing your implementation

[Your decision about which technology](/en-us/azure/storage/common/nfs-comparison) to implement depends on your business use cases, the protocols required for your files, and your performance goals. We review considerations for using Azure Blob Storage and Azure Files. Another option is to use [Azure NetApp Files](/en-us/azure/azure-netapp-files/), which is a fully managed, highly available, enterprise-grade NAS service. Azure NetApp Files can handle the most demanding, high-performance, low-latency workloads. You can migrate workloads that are deemed "unmigratable."

The following table compares features and uses cases for these three implementation options. Consider how you might implement Azure Blob Storage or Azure NetApp Files instead of Azure Files storage for Tailwind Traders.

| Comparison | Azure Blob Storage | Azure Files | Azure NetApp Files |
| --- | --- | --- | --- |
| **Description** | Azure Blob Storage is best suited for large scale read-heavy sequential access workloads where data is ingested once and modified later.   Blob Storage offers the lowest total cost of ownership, if there's little or no maintenance. | Azure Files is a highly available service best suited for random access workloads.   For NFS shares, Azure Files provides full POSIX file system support and can easily be used from container platforms like Azure Container Instance (ACI) and Azure Kubernetes Service (AKS). | Azure NetApp Files is a fully managed file service in the cloud, powered by NetApp, with advanced management capabilities.   Azure NetApp Files is suited for workloads that require random access and provides broad protocol support and data protection capabilities. |
| **Use cases** | Large scale analytical data, Throughput sensitive high-performance computing, Backup and archive, Autonomous driving, Media rendering, or Genomic sequencing | Shared files, Databases, Home directories, Traditional applications, ERP, CMS, NAS migrations that don't require advanced management, Custom applications that require scale-out file storage | On-premises enterprise NAS migration that requires rich management capabilities, Latency sensitive workloads like SAP HANA, Latency-sensitive, or IOPS intensive high performance compute, Workloads that require simultaneous multi-protocol access |
| **Available protocols** | - NFS 3.0   - REST   - Data Lake Storage Gen2 | - SMB   - NFS 4.1   - REST | - NFS 3.0 and 4.1   - SMB |
| **Performance (per volume)** | Up to 20,000 IOPS. Up to 15 GiB/s throughput. | Up to 100,000 IOPS. Up to 10 GiB/s throughput | Up to 460,000 IOPS. Up to 4.5 GiB/s throughput for regular volumes. Up to 10 GiB/s throughput for large volumes. |

Tip

Learn more about file based workloads in the [Introduction to Azure NetApp Files](/en-us/training/modules/introduction-to-azure-netapp-files/) training module.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (7/10): Design for Azure managed disks

[Read in English](#)

# Design for Azure managed disks

Azure offers many disk solutions. In this module, we examine how to work with data disks by using Azure managed disks.

Data disks are used by virtual machines to store data like database files, website static content, or custom application code. The number of data disks you can add depends on the virtual machine size. Each data disk has a maximum capacity of 32,767 GB.

Tip

Microsoft recommends always using [Azure managed disks](/en-us/azure/virtual-machines/managed-disks-overview). You specify the disk size, the disk type, and provision the disk. Azure handles the remaining operations.

### Things to know about managed disks

Azure offers several types of managed disks. The following table shows a [comparison of four data disk types](/en-us/azure/virtual-machines/disks-types#disk-type-comparison).

| Comparison | Ultra-disk | Premium SSD | Standard SSD | Standard HDD |
| --- | --- | --- | --- | --- |
| **Disk type** | SSD | SSD | SSD | HDD |
| **Scenario** | IO-intensive workloads, such as SAP HANA, top tier databases like SQL Server and Oracle, and other transaction-heavy workloads | Production and performance sensitive workloads | Web servers, Lightly used enterprise applications, development, and testing | Backup, Noncritical, Infrequent access |

#### Choose an encryption option

There are several encryption types available for your managed disks.

* **[Azure Disk Encryption (ADE)](/en-us/azure/virtual-machines/linux/disk-encryption-overview)** encrypts the VM's virtual hard disks (VHDs). If VHD is protected with ADE, the disk image is accessible only by the VM that owns the disk.
* **[Server-Side Encryption (SSE)](/en-us/azure/virtual-machines/disk-encryption)** is performed on the physical disks in the data center. If someone directly accesses the physical disk, the data is encrypted. When the data is accessed from the disk, it's decrypted and loaded into memory. This form of encryption is also referred to as *encryption at rest* or Azure Storage encryption.
* **[Encryption at host](/en-us/azure/virtual-machines/disk-encryption)** ensures that data stored on the VM host is encrypted at rest and flows encrypted to the Storage service. Disks with encryption at host enabled aren't encrypted with SSE. Instead, the server hosting your VM provides the encryption for your data, and that encrypted data flows into Azure Storage.

### Things to consider when using managed disks

Think about what data disk types are needed for Tailwind Traders. Consider your scenarios, throughput, and IOPS.

* **Consider your scenarios, throughput, and IOPS**. Compare disk types and choose the data disks that satisfy your business scenarios, and throughput and IOPS requirements. For more information, see [Select a disk type for Azure IaaS VMs - managed disks](/en-us/azure/virtual-machines/disks-types)

  + **Ultra-disk storage**: Azure Ultra Disk storage provides the best performance. Choose this option when you need the fastest storage performance in addition to high throughput, high input/output operations per second (IOPS), and low latency. Ultra-disk storage might not be available in all regions.
  + **Premium SSD storage**: Azure Premium SSD-managed disks provide high throughput and IOPS with low latency. These disks offer a slightly less performance compared to Ultra Disk Storage. Premium SSD storage is available in all regions.
  + **Standard SSD**: Azure Standard SSD-managed disks are a cost-effective storage option for VMs that need consistent performance at lower speeds. Standard SSD disks aren't as fast as Premium SSD disks or Ultra Disk Storage. You can attach Standard SSD disks to any VM.
  + **Standard HDD**: In Azure Standard HDD-managed disks, data is stored on conventional magnetic disk drives that have moving spindles. Disks are slower and the variation in speeds is higher compared to solid-state drives (SSDs). Like Standard SSD disks, you can use Standard HDD disks for any VM.
* **Consider data caching**. Improve performance with disk caching. Azure Virtual Machines [disk caching](/en-us/azure/virtual-machines/premium-storage-performance#disk-caching) optimizes read and write access to the virtual hard disk (VHD) files. The VHDs are attached to Azure Virtual Machines. For OS disks, the default cache setting is `ReadWrite`, and for data disks, the default is `ReadOnly`.

  Warning

  Disk caching isn't supported for disks 4 TiB and larger. When multiple disks are attached to your Virtual Machine, each disk smaller than 4 TiB supports caching. Changing the cache setting of an Azure disk, detaches and reattaches the target disk. When it's the OS disk, the VM is restarted.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (8/10): Design for storage security

[Read in English](#)

# Design for storage security

Azure Storage provides a layered security model that lets you secure and control the level of access to your storage accounts. The model consists of several storage security options, including firewall policies, customer-managed keys, and endpoints. This video from the Developers course highlights storage security features.

### Things to know about storage security

Let's take a look at some best practices for storage security. Think about options can be used for the Tailwind Traders infrastructure.

* [Azure security baseline for Azure Storage](/en-us/security/benchmark/azure/baselines/storage-security-baseline) grants limited access to Azure Storage resources. Azure security baseline provides a comprehensive list of ways to secure your Azure storage.
* [Shared access signatures (SAS)](/en-us/azure/storage/common/storage-sas-overview) provide secure delegated access to resources in your storage account. With a SAS, you have granular control over how a client can access your data.
* [Firewall policies and rules](/en-us/azure/storage/common/storage-network-security) limit access to your storage account. Requests can be limited to specific IP addresses or ranges, or to a list of subnets in an Azure virtual network. The Azure Storage firewall provides access control for the public endpoint of your storage account.
* [Secure transfer](/en-us/azure/storage/common/storage-require-secure-transfer) enables an Azure storage account to accept requests from secure connections. When you require secure transfer, any requests originating from nonsecure connections are rejected. Microsoft recommends that you always require secure transfer for all your storage accounts.
* Data in your storage account is automatically encrypted. Azure Storage encryption offers two ways to manage encryption keys at the storage account level:

  + Microsoft-managed keys: By default, Microsoft manages the keys used to encrypt your storage account.
  + [Customer-managed keys](/en-us/azure/storage/common/storage-encryption-key-model-get): You can optionally choose to manage encryption keys for your storage account. These keys must be stored in Azure Key Vault.

### Things to consider when implementing storage security

You review some of the security options for Azure Storage. Take a few minutes to determine how you can configure security for Tailwind Traders.

* **Consider Azure security baseline options**. Review the comprehensive options provided by Azure security baseline provides to secure your Azure storage. Grant limited access to Azure Storage resources.
* **Consider shared access signatures**. Specify what Tailwind Traders resources clients can access. Define the access permissions for resources. Configure how long the SAS remains valid.
* **Consider firewall policies and rules**. Limit requests to IP addresses or subnets in an Azure virtual network. Use the Azure Storage firewall to block all access through the public endpoint when using private endpoints. Select trusted Azure platform services to access the storage account securely.
* **Consider private endpoints**. Add private endpoints to create a special network interface for an Azure service in your virtual network. When you implement a private endpoint for your storage account, it provides secure connectivity between clients on your virtual network and your storage.

  ![Diagram of a private endpoint that uses a private link to Azure storage accounts.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-non-relational-data/media/private-links.png)
* **Consider secure transfer**. (Microsoft recommended) Always require secure transfer for all your Azure storage accounts. In the Azure portal, choose **Enable secure transfer** for your storage accounts. The `Secure transfer required` property is enabled by default when an Azure storage account is created.
* **Consider customer-managed keys**. Manage encryption keys for your storage account by using customer-managed keys stored in Azure Key Vault. Customer-managed keys give you full control over access to your encryption keys and encrypted data.

Tip

There is a lot more to learn about storage security in the [Plan and implement security for storage](/en-us/training/modules/security-storage/) training module.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (9/10): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders wants to reduce storage costs by reducing duplicate content and migrating it to the cloud, when possible. The company is interested in a solution that centralizes maintenance while providing nation-wide access for customers. Customers should be able to browse and purchase items online even an entire Azure region goes offline. Here are some specific requirements:

* **Warranty document retention.** The Compliance and Legal teams require warranty documents be kept for three years.
* **New photos and videos.** Each product has an accompanying photo or video to demonstrate the product.
* **External vendor development.** A vendor creates and develops some of the online e-commerce features. The developer needs access to the HTML files, but only during the development phase.
* **Product catalog updates.** The product catalog is updated every few months. Older versions of the catalog aren't viewed frequently, but they must be available immediately, if accessed.

1.

What's the best way for Tailwind Traders to protect their warranty information?

Legal hold policy

Time-based retention policy

Private endpoint for storage account

2.

Which storage option should Tailwind Traders use for their photos and videos?

Blob Storage

Azure Files

Disk storage

3.

How can you provide your developers with access to the business e-commerce HTML files?

Enable secure transfer

Enable firewall policies and rules

Shared access signatures

4.

Which access tier should be used for the older versions of the product catalog?

Hot access tier

Cold or Cool access tier

Archive access tier

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (1/3): Design a data storage solution for non-relational data

### Unit (10/10): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to design for unstructured nonrelational data. You compared the features of different types of Azure storage accounts and Storage access tiers. You explored scenarios for using Azure Blob Storage, Azure managed disks, Azure Files, and Azure NetApp Files. You reviewed how to implement support for data redundancy, and examined options for storage security, including customer-managed encryption keys, and secure transfer.

### Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* My company has a large amount of unstructured data storage. How can this data be hosted in Azure?
* How can I migrate data to Azure storage? How do I decide between the different migration options?
* How do I select an Azure storage replication strategy? Provide example usage cases.
* How can I minimize the cost of Azure storage? Specifically review cost saving options for Blob storage.
* List at least 10 best practices to ensure my Azure storage is secure. Group the suggestions by ease of implementation and explain.

### Learn more with Azure documentation

* Read an [introduction to Azure Storage](/en-us/azure/storage/common/storage-introduction?toc=/azure/storage/blobs/toc.json).
* Review [Azure Storage options](/en-us/azure/cloud-adoption-framework/ready/considerations/storage-options).
* Examine [Azure disk storage options](/en-us/azure/virtual-machines/managed-disks-overview).
* Configure [Azure security baseline for Azure Storage](/en-us/security/benchmark/azure/baselines/storage-security-baseline).
* Discover more about [Azure Blob Storage](/en-us/azure/storage/blobs/storage-blobs-overview).
* Explore more about [Azure Files](/en-us/azure/storage/files/storage-files-introduction).
* Read more about [Azure NetApp Files](/en-us/azure/azure-netapp-files/azure-netapp-files-introduction).

### Learn more with self-paced training

* Configure [Azure Blob Storage](/en-us/training/modules/configure-blob-storage/).
* Choose a [data storage approach in Azure](/en-us/training/modules/choose-storage-approach-in-azure/).

---


## Module (2/3): Design a data storage solution for relational data

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (1/10): Introduction

[Read in English](#)

# Introduction

Many organizations have an aging or under-engineered data platform strategy. There's a significant trend of moving existing systems to the cloud, building new AI-ready applications quickly with the cloud, and offloading some on-premises costs. Organizations are seeking to design a plan for how to move their data workloads to the cloud. Administrators want to understand how to set up their organizations for success.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. The company operates retail hardware stores across the globe and online. It currently manages an on-premises datacenter that hosts the company's retail website. The datacenter also stores all of the data and streaming video for its applications. The on-premises SQL Server provides storage for customer data, order history, and product catalogs. SQL Server also serves as data storage for the internal-only training portal website. The company wants to effectively manage their database needs by migrating their infrastructure to the cloud.

As you work through this lesson, suppose you're the CTO for Tailwind Traders. You're tasked with finding a cost efficient database solution that provides low latency and high availability. In this module, you explore different storage solutions that solve different types of problems. You review storage options offered by Azure SQL Database, Azure SQL Managed Instance, and SQL Server in an Azure virtual machine. You discover how to work with data in Azure SQL Edge and Azure Cosmos DB. You also learn how to design your solution with data protection.

### Learning objectives

In this module, you learn how to:

* Design for Azure SQL Database.
* Design for Azure SQL Managed Instance.
* Design for SQL Server on Azure Virtual Machines.
* Recommend a solution for database scalability.
* Recommend a solution for database availability.
* Design protection for data at rest, data in transmission, and data in use.
* Design for Azure Cosmos DB and Cosmos DB Table API.

### Skills measured

The content in this module helps you prepare for [Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions](/en-us/credentials/certifications/exams/az-305/). The module concepts are covered in:

Design data storage solutions

* Design a data storage solution for relational data

  + Recommend a solution for storing relational data.
  + Recommend a database service tier and compute tier.
  + Recommend a solution for database scalability.
  + Recommend a solution for data protection.

### Prerequisites

* Conceptual knowledge of SQL Server.
* Working experience with database solutions.

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (2/10): Design for Azure SQL Database

[Read in English](#)

# Design for Azure SQL Database

Relational data is a type of structured data that has a shared schema. The data is stored in database tables with rows, columns, and keys, and used for application storage like e-commerce websites. As the CTO for Tailwind Traders, you're responsible for designing databases for Azure to support existing structured data on-premises. You're looking for a storage solution to support existing data and future relational data workloads initiated by the company.

Within the umbrella of the Azure SQL platform, there are many AI-ready deployment options and choices to consider. This video reviews five options that give you the flexibility to get and pay for exactly what you need in your storage solution.

## Azure SQL Database

In this unit, we look at Azure SQL Database and SQL Database elastic pools. In the following units, we examine SQL Server on Azure Virtual Machines, along with Azure SQL Managed Instance and instance pools.

Azure SQL Database is a PaaS deployment option of Azure SQL that abstracts both the OS and the SQL Server instance. An Azure SQL database is a fully managed service. You don't have to deal with complex database tasks like configuring and managing high availability, tuning, and backups. The service automatically upgrades each SQL database to run the most recent version of SQL Server. You get the latest SQL Server capabilities without having to perform manual updates.

### Things to know about Azure SQL Database

Review the following characteristics of the SQL Database deployment option:

* It's a highly scalable, intelligent, relational database service built for the cloud with the industry's highest availability.
* SQL Database is the only deployment option that supports scenarios that require large databases (currently up to 100 TB) or autoscaling for unpredictable workloads (serverless).
* You can create a **SQL Database elastic database pool**, where all databases in the pool share the same set of compute and storage resources. Each database can use the resources it needs, within the limits you set, depending on current load.
* There are two primary pricing options for SQL Database: DTU and vCore. A serverless option is also available for a single database.

  ![Diagram of the two primary Azure SQL Database pricing options, vCore and DTU.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/select-azure-sql-database-pricing-model.png)

  + **vCore**: A vCore is a virtual core. You choose the number of virtual cores and have greater control over your compute costs. This option supports the Azure Hybrid Benefit for SQL Server and reserved capacity (pay in advance).
  + **DTU**: A DTU (Database Transaction Unit) is a combined measure of compute, storage, and I/O resources. The DTU option is an easy, preconfigured purchase option.
  + **Serverless**: A compute tier for single databases in SQL Database. The serverless model automatically scales compute, based on workload demand, and bills only for the amount of compute used.

#### Business scenario

Let's explore a business scenario for Azure SQL Database. AccuWeather has been analyzing and predicting the weather for more than 55 years. The company chose the Azure platform for its big data, machine learning, and AI capabilities. AccuWeather wants to focus on building new models and applications, not on managing databases. The company chose SQL Database to use with other services, like Azure Data Factory and Azure Machine Learning to quickly and easily deploy new internal applications to make sales and customer predictions.

![Illustration that shows a business scenario for Azure SQL Database.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/azure-sql-database.png)

### Things to consider when using Azure SQL Database

Consider how Azure SQL Database can be included in your relational data storage plan for Tailwind Traders:

* **Consider vCore pricing**. (Microsoft recommended) Select compute and storage resources independently for multiple SQL databases or an elastic database pool. Use Azure Hybrid Benefit for SQL Server or reserved capacity (pay in advance) to save money. You control the compute and storage resources that you create and pay for.
* **Consider DTU pricing**. Choose this easy, preconfigured purchase plan for a bundled measure of compute, storage, and I/O resources to support multiple SQL databases. This option isn't available for Azure SQL Managed Instance.
* **Consider serverless option**. Use the serverless compute tier for a single SQL database. You're billed only for the amount of compute used.
* **Consider elastic database pools**. Buy a set of compute and storage resources to share among all SQL databases in an elastic pool. For more information, see [SQL elastic pools](/en-us/azure/azure-sql/database/elastic-pool-overview).

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (3/10): Design for Azure SQL Managed Instance

[Read in English](#)

# Design for Azure SQL Managed Instance

Azure SQL Managed Instance is a PaaS deployment option of Azure SQL. As with Azure SQL Database, Azure SQL Managed Instance is a fully managed service. It provides an instance of SQL Server, but removes much of the overhead of managing a virtual machine. You can deploy a single managed instance or a managed instance pool.

![Illustration that shows the Azure SQL Managed Instance types.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/sql-managed-instance-types.png)

### Things to know about Azure SQL Managed Instance

Review the following characteristics of the SQL Managed Instance deployment option.

* You can use SQL Managed Instance to do lift-and-shift migrations to Azure without having to redesign your applications.
* Azure SQL Managed Instance is ideal for customers interested in instance-scoped features, such as SQL Server Agent, Common language runtime (CLR), Database Mail, Distributed transactions, and Machine Learning Services.
* SQL Managed Instance uses vCores mode. You can define the maximum CPU cores and maximum storage allocated to your managed instance. All databases within the managed instance share the resources allocated to the instance.
* Most of the features available in SQL Server are available in SQL Managed Instance. Review this [comparison of SQL Database and SQL Managed Instance](/en-us/azure/azure-sql/database/features-comparison).

#### Business scenario

Let's explore a business scenario for Azure SQL Managed Instance. Komatsu is a manufacturing company that produces and sells heavy equipment for construction. The company had multiple mainframe applications for different types of data. Komatsu wants to consolidate these applications to get an overall view. Additionally, Komatsu wants a way to reduce overhead. Because the company uses a large surface area of SQL Server features, the IT department wants to move to Azure SQL Managed Instance. They were able to move about 1.5 TB of data smoothly and gained many benefits. With the deployment to Azure SQL Managed Instance, the company gains automatic patching and version updates, automated backups, high availability, and reduced management overhead.

![Illustration that shows a business scenario for Azure SQL Managed Instance.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/sql-managed-instance.png)

### Things to consider when using Azure SQL Managed Instance

Consider how Azure SQL Managed Instance can be included in your relational data storage plan for Tailwind Traders:

* **Consider instance-scoped features**. Use instance-scoped features of Azure SQL Managed Instance like Service Broker, CLR, SQL Server Agent, and Linked servers. Migrate your relational and structured data to Azure without rearchitecting your applications.
* **Consider instance scalability**. Add scalability for your instance by enabling vCores mode. You can define the maximum CPU cores and storage for your instances, so all databases in the instance share the same resources.

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (4/10): Design for SQL Server on Azure Virtual Machines

[Read in English](#)

# Design for SQL Server on Azure Virtual Machines

SQL Server on Azure Virtual Machines is a version of SQL Server that runs on an Azure virtual machine (VM). This service lets you use full versions of SQL Server in the cloud without having to manage your on-premises machines. Azure VMs come in many sizes and can be run in diverse geographic regions. Each SQL Server VM can be created to meet specific version and operating system requirements, which make them a good option for handling different SQL Server workloads.

### Things to know about SQL Server on Azure Virtual Machines

Review the following characteristics of the SQL Server on Azure Virtual Machines deployment option:

* When you run SQL Server on Azure Virtual Machines, you have access to the full capabilities of SQL Server.
* All of your SQL Server skills should directly transfer during the migration, and Azure can help automate backups and security patches.
* Unlike the Azure SQL Database and Azure SQL Managed Instance deployment options, you're responsible for version update operations for the OS and SQL Server.

#### Business scenario

Let's explore a business scenario for SQL Server on Azure Virtual Machines. AllScripts is a leading manufacturer of healthcare software. The company serves physician practices, hospitals, health plans, and the pharmaceutical industry. To transform its applications frequently, and host them securely and reliably, AllScripts wants to quickly move its data to Azure. In just three weeks, the company used Azure Site Recovery to migrate dozens of acquired applications running on approximately 1,000 VMs to Azure.

![Illustration that shows a business scenario for SQL Server on Azure Virtual Machines.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/sql-server.png)

### Things to consider when using SQL Server on Azure Virtual Machines

Consider how SQL Server on Azure Virtual Machines can be included in your relational data storage plan for Tailwind Traders:

* **Consider server access**. Access your SQL Server and operating system server by implementing SQL Server on your virtual machines. Expansive support is provided for SQL Server and operating system versions.
* **Consider automated management**. Use the automated management features of SQL Server for your virtual machines.
* **Consider Azure Hybrid Benefit**. Exercise the [Azure Hybrid Benefit](https://azure.microsoft.com/pricing/hybrid-benefit/faq/) for existing on-premises Windows Server and SQL Server licenses.

## Compare Azure SQL deployment options

You review the different Azure SQL deployment options. Compare the solution features and recommended usage scenarios, and think about which options support the Tailwind Traders organization.

| Compare | SQL Database | SQL Managed Instance | SQL Server on Azure Virtual Machines |
| --- | --- | --- | --- |
| **Scenarios** | Best for modern cloud applications, hyperscale, or serverless configurations | Best for most lift-and-shift migrations to the cloud, instance-scoped features | Best for fast migrations, and applications that require OS-level access |
| **Features** | ***Single database***   - Hyperscale storage (for databases up to 100 TB)   - Serverless compute   - Fully managed service    ***Elastic pool***   - Resource sharing between multiple databases for price optimization   - Simplified performance management for multiple databases   - Fully managed service | ***Single instance***   - SQL Server surface area (vast majority)   - Native virtual networks   - Fully managed service    ***Instance pool***   - Pre-provision compute resources for migration   - Cost-efficient migration   - Host smaller instances (2vCore)   - Fully managed service | ***Azure Virtual Machines***   - SQL Server access   - OS-level server access   - Expansive version support for SQL Server   - Expansive OS version support   - File stream, Microsoft Distributed Transaction Coordinator (DTC), and Simple Recovery model   - SQL Server Integration Services (SSIS), SQL Server Reporting Services (SSRS), and SQL Server Analysis Services (SSAS) |

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (5/10): Recommend a solution for database scalability

[Read in English](#)

# Recommend a solution for database scalability

As the CTO for Tailwind Traders, you're interested in a low latency and high availability database solution to store relational data. After reviewing the five deployment options, you decide to implement Azure SQL Database for its fully managed service features. You're hoping to gain the high availability SLA offered in the Business Critical service tier when using availability zones.

Your next decision is how to support scalability for a relational database. You need a dynamically scalable solution that can handle an expanding number of requests over time without a negative effect on availability or performance.

## Azure SQL Database and dynamic scalability

Azure SQL Database supports dynamic scalability. You can easily change resources allocated to your databases, such as CPU power, memory, I/O throughput, and storage with minimal downtime. Use the Azure portal to scale an Azure SQL Database without changing the existing infrastructure or purchasing new hardware.

### Things to know about dynamic scalability

Review the following characteristics of dynamic scalability for an Azure SQL database:

* Choose DTU or vCore models, and define the maximum amount of resources to assign to each database with a single database implementation.
* Use elastic database pools, and purchase resources for the group, and set minimum and maximum resource limits for the databases within the pool.
* Implement vertical or horizontal scaling:

  + **Vertical**: Increase or decrease the compute size of an individual database, also called *scaling up*. Implement vertical scaling by using SQL Database elastic database pools. When you have low average utilization, but infrequent, high utilization spikes, you can allocate enough capacity in the pool to manage the spikes for the group.
  + **Horizontal**: Add or remove databases to adjust capacity or overall performance, also called *scaling out*. Apply horizontal scaling by using sharding to partition data or read scale-out provisioning.

#### Business scenario

Let's explore a business scenario for using vertical scaling. A small business experiences rapid growth globally. The company needs to maintain and scale separate SQL databases for each location. The rates of growth and database load vary significantly. Resource requirements are unpredictable. The ideal dynamic scaling solution is to use SQL elastic database pools with vertical scaling. You can scale, manage performance, and manage costs for a set of SQL databases. For more information, see [SQL elastic database pools](/en-us/azure/azure-sql/database/elastic-pool-overview).

[![Diagram of SQL elastic database pools and the scaling capability for different service tiers.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/elastic-pools.png)](../../wwl-azure/design-data-storage-solution-for-relational-data/media/elastic-pools.png#lightbox)

### Things to consider when choosing scalability solutions

Review the following scaling scenarios, and think about which database scaling strategy can work for Tailwind Traders.

| Scenario | Scaling solution |
| --- | --- |
| Manage and scale multiple Azure SQL databases that have varying and unpredictable resource requirements | **Elastic database pools and vertical scaling**. Use elastic database pools to ensure databases get the performance resources they need when they need it. Elastic pools provide a simple resource allocation mechanism within a predictable budget. There's no per-database charge for elastic pools. You're billed for each hour a pool exists at the highest eDTU or vCores, regardless of usage or whether the pool was active for less than an hour. |
| Different sections of a database reside in different geographic locations for compliance reasons | **Horizontal scaling and sharding**. Use sharding to split your data into several databases and scale them independently. The shard map manager is a special database that maintains global mapping information about all shards (databases) in a shard set. The metadata allows an application to connect to the correct database based on the value of the sharding key. |
| Dependency support for commercial BI or data integration tools, where multiple databases contribute rows into a single overall result for use in Excel, Power BI, or Tableau | **Elastic database tools and elastic query**. Use the Elastic database tools elastic query feature to access data spread across multiple databases. Elastic query is available on the Standard tier. Querying can be done in T-SQL that spans multiple databases in Azure SQL Database. Run cross-database queries to access remote tables, and to connect tools (Excel, Power BI, Tableau, and so on) and query across data tiers. You can scale out queries to large data tiers and visualize the results in business intelligence reports. |

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (6/10): Recommend a solution for database availability

[Read in English](#)

# Recommend a solution for database availability

Azure SQL provides varying levels of database availability options and capabilities according to service tiers. The service tier determines the underlying architecture of the database or managed instance that you deploy.

### Things to know about General Purpose availability

SQL databases and managed instances in the General Purpose (or Standard) service tier have the same availability architecture.

[![Diagram that shows SQL database high availability in the vCore General Purpose tier.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/general-purpose.png)](../../wwl-azure/design-data-storage-solution-for-relational-data/media/general-purpose-large.png#lightbox)

The image illustrates the availability architecture for the vCore General Purpose (or DTU Standard) tier:

* The application connects to the server name, which connects to a gateway **GW** that points the application to the server to connect to. The application is running on a VM.
* The General Purpose tier uses remote storage. The primary replica uses locally attached SSD for the temporary database, **tempdb**.
* The data and log files are stored in Azure Premium Storage, which is locally redundant storage. Multiple copies are stored in one zone of a region.
* The backup files are stored in Azure Standard Storage, which is RA-GRS by default. It's globally redundant storage with copies in multiple regions.

All of Azure SQL is built on Azure Service Fabric, which serves as the Azure backbone. If Azure Service Fabric determines that a failover needs to occur, the failover is similar to that of a failover cluster instance (FCI). The service fabric locates a node with spare capacity and spins up a new SQL Server instance. The database files are attached, recovery is run, and gateways are updated to point applications to the new node. No virtual network or listener or updates are required. These features are built in.

### Things to know about Business Critical availability

In the Business Critical (or Premium) tier, you can generally achieve the highest performance and availability of all Azure SQL service tiers. This tier is meant for mission-critical applications that need low latency and minimal downtime.

[![Diagram that shows SQL database high availability in the vCore Business Critical tier.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/business-critical.png)](../../wwl-azure/design-data-storage-solution-for-relational-data/media/business-critical-large.png#lightbox)

The image illustrates the availability architecture for the vCore Business Critical (or DTU Premium) tier:

* Database availability in the Business Critical tier is like deploying an Always On availability group behind the scenes.
* Unlike the General Purpose tier, the data and log files all run on direct-attached SSD, which significantly reduces network latency.
* In this tier, there are three secondary replicas. One secondary replica can be used as a read-only endpoint (at no extra charge). A transaction can complete a commit when at least one secondary replica completes the change.

### Things to know about Hyperscale availability

The Hyperscale service tier is available only in Azure SQL Database. This service tier has a unique architecture because it uses a tiered layer of caches and page servers to expand the ability to quickly access database pages without having to access the data file directly.

[![Diagram that shows SQL database high availability in the vCore Hyperscale tier.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/hyperscale-architecture.png)](../../wwl-azure/design-data-storage-solution-for-relational-data/media/hyperscale-architecture-large.png#lightbox)

The image illustrates the availability architecture for the vCore Hyperscale tier:

* The Hyperscale tier architecture uses paired page servers. You can scale horizontally to put all the data in caching layers.
* The Hyperscale architecture supports databases as large as 100 TB.
* This tier uses snapshots, which allow for nearly instantaneous database backups, regardless of database size.
* Database restores take minutes rather than hours or days.
* You can scale up or down in constant time to accommodate your workloads.

### Things to consider when choosing database availability

The following table compares support for database availability across the vCore service tiers. For the DTU model, you can equate the Basic and Standard tiers to the vCore General Purpose tier, and the Premium tier to the vCore Business Critical tier. The DTU model doesn't offer a Hyperscale tier. As you compare the support options, think about which service tier meets the database availability requirements for Tailwind Traders.

| SQL Database/SQL Managed Instance vCore tiers | SQL Database DTU tiers | Database availability support |
| --- | --- | --- |
| **General Purpose** | **Standard** or **Basic** | Provides balanced compute and storage options for business workloads |
| **Business Critical** | **Premium** | Meets low latency requirements and enables highest resilience to failures for business applications |
| **Hyperscale** | No applicable tier | Offers highly scalable storage and meets read-scale requirements for business workloads |

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (7/10): Design security for data at rest, data in motion, and data in use

[Read in English](#)

# Design security for data at rest, data in motion, and data in use

Many organizations use Azure SQL Database for large customer databases that store phone numbers, addresses, orders, and credit card information.
They need a security solution to prevent unauthorized data access to their cloud hosted databases. Classifying stored data by sensitivity and business scenario helps organizations determine the risks associated with their data.

There are three basic tenets of good information security: data discovery, classification, and protection. In this unit, we review different data states and encryption methods to apply these tenets in a strong security solution.

## Data encryption for structured data

Data exists in three basic states: data at rest, data in motion, and data in process.

* **Data at rest** is data on a storage device that isn't being moved or used. Data at rest includes archived email messages stored in your Outlook inbox, or files on your laptop that you aren't using. Data encryption at rest is a mandatory step toward data privacy, compliance, and data sovereignty.
* **Data in motion** (also called *data in transit*) is data that's being moved from one device to another within a private network or public network like the internet. Data in motion can also be data that's being read (used) but not changed. Data in motion includes email messages in transit, browsing internet websites, or using company applications like an organization chart.
* **Data in process** is data that's open and being changed. Data in process includes writing an email message, saving your work files, or ordering from a website.

There are different encryption methods for each of data state. The following table summarizes the methods.

| Data state | Encryption method | Encryption level |
| --- | --- | --- |
| **Data at rest** | Transparent data encryption (TDE) | Always encrypted. |
| **Data in motion** | Secure Socket Layers and Transport Layer Security (SSL/TLS) | Always encrypted. |
| **Data in process** | Dynamic data masking | Specific data is unencrypted. Remaining data is encrypted. |

### Things to know about data encryption

* Transparent data encryption (TDE) protects Azure SQL Database, Azure SQL Managed Instance, and Azure Synapse Analytics against the threat of malicious offline activity by encrypting data at rest. TDE performs real-time encryption and decryption of the database, associated backups, and transaction log files at rest without requiring changes to the application. TDE is enabled by default to all newly deployed Azure SQL Databases.
* Azure SQL Database, Azure SQL Managed Instance, and Azure Synapse Analytics enforce Secure Socket Layers and Transport Layer Security (SSL/TLS) encryption always for all connections. This level of encryption ensures all data is encrypted "in transit" between the client and server. Transport Layer Security (TLS) is used by all drivers that Microsoft supplies or supports for connecting to databases in Azure SQL Database or Azure SQL Managed Instance.
* Data-in-use employs a policy-based security feature called *dynamic data masking*. This feature hides the sensitive data in the result set of a query over designated database fields, while the data in the database remains unchanged. Dynamic data masking helps prevent unauthorized access to sensitive data by enabling customers to designate how much of the sensitive data to reveal with minimal consequence on the application layer.

  ![Diagram shows how parts of a data block are masked.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/dynamic-data-masking.png)

Tip

Expand your learning with the [Plan and implement security for Azure SQL Database and Azure SQL Managed Instance](/en-us/training/modules/security-azure-sql-database-azure-sql-managed-instance/) learning module.

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (8/10): Design for Azure Cosmos DB and Table Storage

[Read in English](#)

# Design for Azure Cosmos DB and Table Storage

The final option we consider is relational table data storage using Azure Cosmos DB.

[Azure Cosmos DB](https://azure.microsoft.com/services/cosmos-db/) is a fully managed NoSQL database service for modern app development. As a fully managed service, Azure Cosmos DB takes database administration off your hands with automatic management, updates, and patching. It also handles capacity management with cost-effective serverless and automatic scaling options that respond to application needs to match capacity with demand.

### Things to know about Azure Cosmos DB

Review the following characteristics of Azure Cosmos DB and how it can help with relational data storage.

* Azure Cosmos DB has single-digit millisecond response times and guaranteed speed at any scale.
* Azure Cosmos DB offers [multiple database APIs](/en-us/azure/cosmos-db/choose-api), which include NoSQL, MongoDB, PostgreSQL, Cassandra, Gremlin, and Table. These APIs allow your applications to treat Azure Cosmos DB as if it were various other databases technologies, without the overhead of management, and scaling approaches.

  ![Flowchart decision tree to select between Cosmos DB and SQL.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-storage-solution-for-relational-data/media/cosmos-decision-tree.png)
* Applications that are written for Azure Table Storage can migrate to the Azure Cosmos DB Table API with few code changes.
* Azure Cosmos DB Table API and Table Storage share the same table data model and expose the same create, delete, update, and query operations through their SDKs.

### Things to consider when choosing the Azure Cosmos DB Table API

If you currently use Azure Table Storage, you gain many benefits by moving to the Azure Cosmos DB Table API. As you review these benefits, consider how Azure Cosmos DB can be included in your relational data storage plan for Tailwind Traders:

| Feature | Azure Table Storage | Azure Cosmos DB Table API |
| --- | --- | --- |
| **Latency** | Fast, but no upper bounds on latency. | Single-digit millisecond latency for reads and writes, backed with < 10-ms latency reads and < 15-ms latency writes at the 99th percentile, at any scale, anywhere in the world. |
| **Throughput** | Variable throughput model. Tables have a scalability limit of 20,000 operations. | Highly scalable with dedicated reserved throughput per table. Accounts have no upper limit on throughput and support > 10 million operations/s per table (in provisioned throughput mode). |
| **Global distribution** | Single region with one optional readable secondary read region for high availability. | Turnkey global distribution from one to 30+ regions. |
| **Indexing** | Only primary index on PartitionKey and RowKey. No secondary indexes. | Automatic and complete indexing on all properties, no index management. |
| **Query** | Query execution uses index for primary key, and scans otherwise. | Queries can take advantage of automatic indexing on properties for fast query times. |
| **Consistency** | Strong within primary region. | Five well-defined consistency levels to trade off availability, latency, throughput, and consistency. |
| **Pricing** | Consumption-based pricing model. | Available in both consumption-based and provisioned capacity pricing models. |
| **SLAs** | 99.99% availability | 99.99% availability SLA for all single region accounts and all multi-region accounts with relaxed consistency, and 99.999% read availability on all multi-region database accounts. |

Tip

There's a lot more to learn in the [Introduction to Azure Cosmos DB for NoSQL](/en-us/training/modules/introduction-to-azure-cosmos-db-sql-api/) training module.

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (9/10): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders has several workloads that are being migrated to Azure. You're reviewing all application database requirements to recommend the appropriate solution. Your design has to accommodate the following scenarios:

* **Inventory application**. You plan to migrate the inventory application with a database to the cloud, but you use a non-Microsoft application that requires Windows authentication. You also need full control and customization, including OS access.
* **HR application**. You need to migrate the HR application and database to the cloud, and remove some of the management associated with SQL Server. However, your application uses intra-scoped features, CLR and Service Broker capabilities, in SQL Server.
* **Database migration**. There are a few large on-premises SQL server databases that need to be migrated to the cloud. These databases contain anywhere from 40 TB to 80 TB of data.

### Answer the following questions

Choose the best response for each question.

1.

Which Azure SQL deployment option should be the easiest method to migrate the Inventory application?

Azure SQL Managed Instance

Azure SQL Database, single database

SQL Server on Azure Virtual Machines

2.

What's the optimal Azure SQL deployment option to migrate the HR application?

Azure SQL Managed Instance

Azure SQL Database

SQL Server in an Azure virtual machine

3.

Which database service tier best supports the large on-premises database migration?

General Purpose

Hyperscale

Business Critical

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/3): Design a data storage solution for relational data

### Unit (10/10): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned how to design a cost efficient database solution that provides low latency, high availability, and scalability. You examined options for moving relational data workloads to the cloud. You explored scenarios for using Azure SQL Database, Azure SQL Managed Instance, and SQL Server on Azure Virtual Machines. You reviewed how to work with data in Azure SQL Edge, Azure Cosmos DB, and Azure Table Storage. You discovered how to protect data at rest, data in transmission, and data in use by using different security and encryption methods.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* What are the different Azure products for storing relational data? Compare and contrast these products so I know which one to select for my project.
* Provide scalability options for Azure SQL. Provide examples for each option.
* Compare Azure SQL to Cosmos DB. Include examples and pros and cons of using the products.
* Provide scalability options for Cosmos DB. Are there any limits on scalability?

## Learn more with Azure documentation

* Explore [SQL Server on Azure Virtual Machines](https://azure.microsoft.com/services/virtual-machines/sql-server/).
* Explore [Azure SQL Managed Instance](https://azure.microsoft.com/products/azure-sql/managed-instance/).
* Explore [Azure SQL Database](https://azure.microsoft.com/products/azure-sql/database/).
* Read about [Azure Cosmos DB](/en-us/azure/cosmos-db/introduction).
* Review [FAQ about the Table API in Azure Cosmos DB](/en-us/azure/cosmos-db/table/table-api-faq).
* Discover [Azure SQL Database serverless](/en-us/azure/azure-sql/database/serverless-tier-overview).
* Build [scalable cloud databases](/en-us/azure/azure-sql/database/elastic-database-client-library).
* Scale out with [Azure SQL Database](/en-us/azure/azure-sql/database/elastic-scale-introduction).
* Use [elastic pools to manage and scale multiple databases in Azure SQL Database](/en-us/azure/azure-sql/database/elastic-pool-overview).

## Learn more with self-paced training

* Work with [Azure Cosmos DB](/en-us/training/modules/work-with-cosmos-db/).
* Explore [Azure database and analytics services](/en-us/training/modules/azure-database-fundamentals/).
* Explore [relational database services in Azure](/en-us/training/modules/explore-provision-deploy-relational-database-offerings-azure/).

---


## Module (3/3): Design data integration

> **Context**: Module (3/3): Design data integration

### Unit (1/9): Introduction

[Read in English](#)

# Introduction

Azure Architects need to design and recommend data integration solutions to support cloud migration strategies. The cloud data solution must be designed to handle the ingestion, processing, and analysis of data that's too large and complex for traditional database systems.

## Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-integration/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. The company specializes in hardware manufacturing, and operates retail hardware stores across the globe and online. The storage infrastructure holds various data types, including product volume stock, historical data, and production logs. The implementation also supports data streaming from real-time critical manufacturing processes and quality control statistics.

As you work through this lesson, suppose you're the CTO for Tailwind Traders. You're tasked with analyzing and architecting a cloud data solution to handle data that's too large and complex for traditional database systems. You're asked to determine the best approach to combine data from multiple sources. The solution must be able to reformat data into analytical models, and save the models for querying, reporting, and visualization.

### Learning objectives

In this module, you:

* Design a data integration solution with Azure Data Factory.
* Design a data integration solution with Azure Data Lake.
* Design a data integration and analytics solution with Azure Databricks.
* Design a data integration and analytics solution with Azure Synapse Analytics.
* Design strategies for hot, warm, and cold data paths.
* Design an Azure Stream Analytics solution for data analysis.

### Skills measured

The content in this module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module concepts are covered in:

Design data storage solutions

* Design data integration

  + Recommend a solution for data integration.
  + Recommend a solution for data analysis.

### Prerequisites

* Conceptual knowledge of data integration solutions.
* Working experience with data integration solutions.

---

> **Context**: Module (3/3): Design data integration

### Unit (2/9): Design a data integration solution with Azure Data Factory

[Read in English](#)

# Design a data integration solution with Azure Data Factory

[Azure Data Factory](/en-us/azure/data-factory/introduction) is a cloud-based data integration service that can help you create and schedule data-driven workflows. You can use Azure Data Factory to orchestrate data movement and transform data at scale. The data-driven workflows, or *pipelines*, ingest data from disparate data stores. Azure Data Factory is an ETL data integration process, which stands for extract, transform, and load. This integration process combines data from multiple data sources into a single data store.

### Things to know about Azure Data Factory

There are four major steps to create and implement a data-driven workflow in the Azure Data Factory architecture:

1. **Connect and collect**. First, ingest the data to collect all the data from different sources into a centralized location.
2. **Transform and enrich**. Next, transform the data by using a compute service like Azure Databricks and Azure HDInsight Hadoop.
3. **Provide continuous integration and delivery (CI/CD) and publish**. Support CI/CD by using GitHub and Azure Pipelines to deliver the ETL process incrementally before publishing the data to the analytics engine.
4. **Monitor**. Finally, use the Azure portal to monitor the pipeline for scheduled activities and for any failures.

The following diagram shows how Azure Data Factory orchestrates the ingestion of data from different data sources. Data is ingested into a Storage blob and stored in Azure Synapse Analytics. Analysis and visualization components are also connected to Azure Data Factory. Azure Data Factory provides a common management interface for all of your data integration needs.

![Diagram that shows the Azure Data Factory architecture.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-integration/media/azure-data-factory-overview.png)

#### Components of Azure Data Factory

Azure Data Factory has the following components that work together to provide the platform for data movement and data integration.

![Diagram that shows a pipeline, activities, data sets, and linked services in Azure Data Factory.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-integration/media/data-factory-components.png)

* **Pipelines and activities**: Pipelines provide a logical grouping of activities that perform a task. An activity is a single processing step in a pipeline. Azure Data Factory supports data movement, data transformation, and control activities.
* **Datasets**: Datasets are data structures within your data stores.
* **Linked services**: Linked services define the required connection information needed for Azure Data Factory to connect to external resources.
* **Data flows**: Data flows allow data engineers to develop data transformation logic without writing code. Data flow activities can be operationalized by using existing Azure Data Factory scheduling, control, flow, and monitoring capabilities.
* **Integration runtimes**: Integration runtimes are the bridge between the activity and linked Services objects. There are three types of integration runtime: Azure, self-hosted, and Azure-SSIS.

#### Business scenario

A significant challenge for a fast-growing home improvement retailer like Tailwind Traders is that it generates a high volume of data stored in relational, nonrelational, and other storage systems in both the cloud and on-premises. Management wants actionable business insights from this data as near real time as possible. Additionally, the sales team wants to set up and roll out up-selling and cross-selling solutions. How can you create a large-scale data ingestion solution in the cloud? What Azure services and solutions should you adopt to help with the movement and transformation of data between various data stores and compute resources?

Let's review how the Azure Data Factory components are involved in a data preparation and movement scenario for Tailwind Traders. They have many different data sources to connect to and that data needs to be ingested and transformed through stored procedures that are run on the data. Finally, the data should be pushed to an analytics platform for analysis.

* In this scenario, the linked service enables Tailwind Traders to ingest data from different sources and it stores connection strings to fire up compute services on demand.
* You can execute stored procedures for data transformation that happens through the linked service in Azure-SSIS, which is the integration runtime environment for Tailwind Traders.
* The datasets components are used by the activity object and the activity object contains the transformation logic.
* You can trigger the pipeline, which is all the activities grouped together.
* You can use Azure Data Factory to publish the final dataset consumed by technologies, such as Power BI or Machine Learning.

### Things to consider when using Azure Data Factory

Evaluate Azure Data Factory against the following decision criteria and consider how the service can benefit your data integration solution for Tailwind Traders.

* **Consider requirements for data integration**. Azure Data Factory serves two communities: the big data community and the relational data warehousing community that uses SQL Server Integration Services (SSIS). Depending on your organization's data needs, you can set up pipelines in the cloud by using Azure Data Factory. You can access data from both cloud and on-premises data services.
* **Consider coding resources**. If you prefer a graphical interface to set up pipelines, then Azure Data Factory authoring and monitoring tool is the right fit for your needs. Azure Data Factory provides a low code/no code process for working with data sources.
* **Consider support for multiple data sources**. Azure Data Factory supports 90+ connectors to integrate with disparate data sources.
* **Consider serverless infrastructure**. There are advantages to using a fully managed, serverless solution for data integration. There's no need to maintain, configure, or deploy servers, and you gain the ability to scale with fluctuating workloads.

---

> **Context**: Module (3/3): Design data integration

### Unit (3/9): Design a data integration solution with Azure Data Lake

[Read in English](#)

# Design a data integration solution with Azure Data Lake

A data lake is a repository of data stored in its natural format, usually as blobs or files. [Azure Data Lake](/en-us/azure/storage/blobs/data-lake-storage-introduction) Storage is a comprehensive, scalable, and cost-effective data lake solution for big data analytics built into Azure. Azure Data Lake Storage combines a file system with a storage platform to help you quickly identify insights into your data. The solution builds on Azure Blob Storage capabilities to provide optimizations for analytics workloads. This integration enables analytics performance, high-availability, security, and durability capabilities of Azure Storage. In this video, the demonstration is not provided.

Note

The current implementation of the service is Azure Data Lake Storage Gen2.

### Things to know about Azure Data Lake Storage

To better understand Azure Data Lake Storage, let's examine the following characteristics.

* Azure Data Lake Storage can store any type of data by using the data's native format. With support for any data format and massive data sizes, Azure Data Lake Storage can work with structured, semi-structured, and unstructured data.
* The solution is primarily designed to work with Hadoop and all frameworks that use the Apache Hadoop Distributed File System (HDFS) as their data access layer. Data analysis frameworks that use HDFS as their data access layer can directly access.
* Azure Data Lake Storage supports high throughput for input and outputâintensive analytics and data movement.
* The Azure Data Lake Storage access control model supports both Azure role-based access control (RBAC) and Portable Operating System Interface for UNIX (POSIX) access control lists (ACLs).
* Azure Data Lake Storage utilizes Azure Blob replication models. These models provide data redundancy in a single datacenter with locally redundant storage (LRS).
* Azure Data Lake Storage offers massive storage and accepts numerous data types for analytics.
* Azure Data Lake Storage is priced at Azure Blob Storage levels.

#### How Azure Data Lake Storage works

There are three important steps to use Azure Data Lake Storage:

1. **Ingest data**. Azure Data Lake Storage offers many different data ingestion methods:

   * For unplanned data, you can use tools like AzCopy, the Azure CLI, PowerShell, and Azure Storage Explorer.
   * For relational data, the Azure Data Factory service can be used. You can transfer data from any source, such as Azure Cosmos DB, SQL Database, Azure SQL Managed instances, and more.
   * For streaming data, you can use tools like Apache Storm on Azure HDInsight, Azure Stream Analytics, and so on.

   The following diagram shows how unplanned data and streaming data are bulk ingested or unplanned ingested in Azure Data Lake Storage.

   ![Diagram that shows how unplanned data and streaming data are either bulk ingested or unplanned ingested in Azure Data Lake Storage.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-integration/media/data-lake.png)
2. **Access stored data**. The easiest way to access your data is to use Azure Storage Explorer. Storage Explorer is a standalone application with a graphical user interface (GUI) for accessing your Azure Data Lake Storage data. You can also use PowerShell, the Azure CLI, HDFS CLI, or other programming language SDKs for accessing the data.
3. **Configure access control**. Control who can access the data stored in Azure Data Lake Storage by implementing an authorization mechanism. You can choose Azure RBAC or ACL.

#### Business scenario

Tailwind Traders has multiple sources of data, including websites, Point of Sale (POS) systems, social media sites, and Internet of Things (IoT) devices. The company is interested in using Azure to analyze all their business data. You're tasked with providing guidance on how Azure can enhance their existing BI systems. You need to advise the team about how Azure storage capabilities can add value to the company's BI solution. To fulfill the data requirements, you plan to recommend Azure Data Lake Storage. Data Lake Storage provides a repository where you can upload and store huge amounts of unstructured data with an eye toward high-performance big data analytics.

Let's review how Azure Data Lake Storage can be the right choice for the organization's big data requirements.

| Scenario | Solution |
| --- | --- |
| *Provide a data warehouse on the cloud for managing large volumes of data*. | Azure Data Lake Storage runs on virtual hardware on the Azure platform. Storage is scalable, fast, and reliable without incurring massive charges. It separates storage costs from compute costs. As your data volume grows, only your storage requirements change. |
| *Support a diverse collection of data types, such as JSON files, CSV, log files, or other formats*. | Azure Data Lake Storage enables data democratization for your organization by storing all your data formats (including raw data) in a single location. By eliminating data silos, your users can use tools like Azure Data Explorer to access and work with every data item in their storage account. |
| *Enable real-time data ingestion and storage*. | Azure Data Lake Storage can ingest real-time data directly from an instance of Apache Storm on Azure HDInsight, Azure IoT Hub, Azure Event Hubs, or Azure Stream Analytics. It also works with semi-structured data and lets you ingest all your real-time data into your storage account. |

### Things to consider when choosing Azure Blob Storage or Azure Data Lake

The following table compares storage solution criteria for using Azure Blob Storage versus Azure Data Lake. Review the criteria and consider which solution is optimal for Tailwind Traders.

| Compare | Azure Data Lake | Azure Blob Storage |
| --- | --- | --- |
| **Data types** | Good for storing large volumes of text data | Good for storing unstructured nontext based data like photos, videos, and backups |
| **Geographic redundancy** | Must manually configure data replication | Provides geo-redundant storage by default |
| **Namespaces** | Supports hierarchical namespaces | Supports flat namespaces |
| **Hadoop compatibility** | Hadoop services can use data stored in Azure Data Lake | By using Azure Blob Filesystem Driver, applications and frameworks can access data in Azure Blob Storage |
| **Security** | Supports granular access | Granular access isn't supported |

---

> **Context**: Module (3/3): Design data integration

### Unit (4/9): Design a data integration and analytic solution with Azure Databricks

[Read in English](#)

# Design a data integration and analytic solution with Azure Databricks

[Azure Databricks](/en-us/azure/databricks/introduction) is a fully managed, cloud-based Big Data and Machine Learning platform, which empowers developers to accelerate AI and innovation. Azure Databricks provides data science and engineering teams with a single platform for big data processing and Machine Learning. The Azure Databricks managed Apache Spark platform makes it simple to run large-scale Spark workloads.

### Things to know about Azure Databricks

Azure Databricks is entirely based on Apache Spark, and it's a great tool for users who are already familiar with the open-source cluster-computing framework. Databricks is designed specifically for big data processing. Data scientists can take advantage of the built-in core API for core languages like SQL, Java, Python, R, and Scala.

Azure Databricks has a Control plane and a Data plane:

* **Control Plane**: Hosts Databricks jobs, notebooks with query results, and the cluster manager. The Control plane also has the web application, hive metastore, and security access control lists (ACLs), and user sessions. Microsoft manages these components in collaboration with Azure Databricks.
* **Data Plane**: Contains all the Azure Databricks runtime clusters that are hosted within the workspace. All data processing and storage exists within the client subscription. No data processing ever takes place within the Microsoft/Databricks-managed subscription.

Azure Databricks offers three environments for developing data intensive applications.

* **Databricks SQL**: Azure Databricks SQL provides an easy-to-use platform for analysts who want to run SQL queries on their data lake. You can create multiple visualization types to explore query results from different perspectives, and build and share dashboards.
* **Databricks Data Science & Engineering**: Azure Databricks Data Science & Engineering is an interactive *workspace* that enables collaboration between data engineers, data scientists, and machine learning engineers. For a big data pipeline, the data (raw or structured) is ingested into Azure through Azure Data Factory in batches, or streamed near real-time by using Apache Kafka, Azure Event Hubs, or Azure IoT Hub. The data lands in a data lake for long term persisted storage within Azure Blob Storage or Azure Data Lake Storage. As part of your analytics workflow, use Azure Databricks to read data from multiple data sources and turn it into breakthrough insights by using Spark.
* **Databricks Machine Learning**: Azure Databricks Machine Learning is an integrated end-to-end machine learning environment. It incorporates managed services for experiment tracking, model training, feature development and management, and feature and model serving.

#### Business scenario

Let's analyze a scenario for Tailwind Traders in the heavy machinery manufacturing division. Tailwind Traders is using Azure cloud services for their big data needs. They're working with both batch data and streaming data. The division employs data engineers, data scientists, and data analysts who collaborate to produce quick insightful reporting for many stakeholders. To fulfill the big data requirements, you plan to recommend Azure Databricks and implement the Data Science and Engineering environment.

Let's review why Azure Databricks can be the right choice to meet these requirements.

* Azure Databricks provides an integrated Analytics *workspace* based on Apache Spark that allows collaboration between different users.
* By using Spark components like Spark SQL and Dataframes, Azure Databricks can handle structured data. It integrates with real-time data ingestion tools like Kafka and Flume for processing streaming data.
* Secure data integration capabilities built on top of Spark enable you to unify your data without centralization. Data scientists can visualize data in a few steps, and use familiar tools like Matplotlib, ggplot, or d3.
* The Azure Databricks runtime abstracts out the infrastructure complexity and the need for specialized expertise to set up and configure your data infrastructure. Users can use existing languages skills for Python, Scala, and R, and explore the data.
* Azure Databricks integrates deeply with Azure databases and stores like Azure Synapse Analytics, Azure Cosmos DB, Azure Data Lake Storage, and Azure Blob Storage. It supports diverse data store platforms, which satisfies the Tailwind Traders big data storage needs.
* Integration with Power BI allows for quick and meaningful insights, which is a requirement for Tailwind Traders.
* Azure Databricks SQL isn't the right choice because it can't handle unstructured data.
* Azure Databricks Machine Learning is also not the right environment choice because machine learning isn't a requirement in this scenario.

### Things to consider when using Azure Databricks

You can use Azure Databricks as a solution for multiple scenarios. Consider how the service can benefit your data integration solution for Tailwind Traders.

* **Consider data science preparation of data**. Create, clone, and edit clusters of complex, unstructured data. Turn the data clusters into specific jobs. Deliver the results to data scientists and data analysts for review.
* **Consider insights in the data**. Implement Azure Databricks to build recommendation engines, churn analysis, and intrusion detection.
* **Consider productivity across data and analytics teams**. Create a collaborative environment and shared workspaces for data engineers, analysts, and scientists. Teams can work together across the data science lifecycle with shared workspaces, which helps to save valuable time and resources.
* **Consider big data workloads**. Exercise Azure Data Lake and the engine to get the best performance and reliability for your big data workloads. Create no-fuss multi-step data pipelines.
* **Consider machine learning programs**. Take advantage of the integrated end-to-end machine learning environment. It incorporates managed services for experiment tracking, model training, feature development and management, and feature and model serving.

---

> **Context**: Module (3/3): Design data integration

### Unit (5/9): Design a data integration and analytic solution with Azure Synapse Analytics

[Read in English](#)

# Design a data integration and analytic solution with Azure Synapse Analytics

[Azure Synapse Analytics](/en-us/azure/synapse-analytics/overview-what-is) combines features of big data analytics, enterprise data storage, and data integration. The service lets you run queries on serverless data or data at scale. Azure Synapse supports data ingestion, exploration, transformation, and management, and supports analysis for all your BI and machine learning needs.

### Things to know about Azure Synapse Analytics

Azure Synapse Analytics implements a massively parallel processing (MPP) architecture and has the following characteristics.

* The Azure Synapse Analytics architecture includes a *control node* and a pool of *compute nodes*.

  [![Diagram that shows the Azure Synapse Analytics architecture.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-integration/media/azure-synapse.png)](../../wwl-azure/design-data-integration/media/azure-synapse-large.png#lightbox)

  The control node is the brain of the architecture. It's the front end that interacts with all applications. The compute nodes provide the computational power. The data to be processed is distributed evenly across the nodes.
* You submit queries in the form of Transact-SQL statements, and Azure Synapse Analytics runs them.
* Azure Synapse uses a technology named [PolyBase](/en-us/sql/relational-databases/polybase/polybase-guide?) that enables you to retrieve and query data from relational and nonrelational sources. You can save the data read in as SQL tables within the Azure Synapse service.

#### Components of Azure Synapse Analytics

Azure Synapse Analytics is composed of the five elements:

![Diagram that shows an overview of Azure Synapse Analytics capabilities.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-integration/media/azure-synapse-analytics-overview.png)

* **Azure Synapse SQL pool**: Synapse SQL offers both serverless and dedicated resource models to work with a node-based architecture. For predictable performance and cost, you can create dedicated SQL pools. For irregular or unplanned workloads, you can use the always-available, serverless SQL endpoint.
* **Azure Synapse Spark pool**: This pool is a cluster of servers that run Apache Spark to process data. You write your data processing logic by using one of the four supported languages: Python, Scala, SQL, and C# (via .NET for Apache Spark). Apache Spark for Azure Synapse integrates Apache Spark (the open source big data engine used for data preparation, data engineering, ETL, and machine learning).
* **Azure Synapse Pipelines**: Azure Synapse Pipelines applies the capabilities of Azure Data Factory. Pipelines are the cloud-based ETL and data integration service that allows you to create data-driven workflows for orchestrating data movement and transforming data at scale. You can include activities that transform the data as it's transferred, or you can combine data from multiple sources together.
* **Azure Synapse Link**: This component allows you to connect to Azure Cosmos DB. You can use it to perform near real-time analytics over the operational data stored in an Azure Cosmos DB database.
* **Azure Synapse Studio**: This element is a web-based IDE that can be used centrally to work with all capabilities of Azure Synapse Analytics. You can use Azure Synapse Studio to create SQL and Spark pools, define and run pipelines, and configure links to external data sources.

#### Analytical options

Azure Synapse Analytics supports a range of analytical scenarios. As you review the table, consider how the scenarios apply to the Tailwind Traders organization.

| Analysis | Scenario | Description |
| --- | --- | --- |
| *Descriptive* | What is happening? | Azure Synapse applies the dedicated SQL pool capability that enables you to create a persisted data warehouse to analyze *what now* questions. You can make use of the serverless SQL pool to prepare data from files stored in a data lake to create a data warehouse interactively. |
| *Diagnostic* | Why is it happening? | You can use the serverless SQL pool capability within Azure Synapse to interactively explore data within a data lake. Serverless SQL pools can quickly enable a user to search for other data that might help them to understand *why* questions. |
| *Predictive* | What is likely to happen? | Azure Synapse Analytics uses its integrated Apache Spark engine and Azure Synapse Spark pools for predictive analytics. It combines this action with other services, such as Azure Machine Learning Services and Azure Databricks to help you answer *what future* questions. |
| *Prescriptive* | What needs to be done? | You can use prescriptive analytics real-time or near real-time data to help you identify solutions for your *what action* questions. Azure Synapse Analytics provides this capability through Apache Spark and Azure Synapse Link, and by integrating streaming technologies like Azure Stream Analytics. |

#### Business scenario

Let's examine a scenario where the company is serving clients with stock market information. You need to provide a combination of batch and stream processing to support the Tailwind Traders infrastructure. The up-to-the-second data might be used to help monitor real time, where an instant decision is required to make informed split-second buy or sell decisions. Historical data is equally important for a view of trends in performance. What kind of data warehouse and data integration solution would you recommend to provide access to the streams of raw data, and the prepared business information derived from this data? With Azure Synapse Analytics, you can ingest data from external sources and then transform and aggregate this data into a format suitable for analytics processing.

### Things to consider when choosing Azure Data Factory or Azure Synapse Analytics

The following table compares storage solution criteria for using Azure Data Factory versus Azure Synapse Analytics. Review the criteria and consider which solution is optimal for Tailwind Traders.

| Compare | Azure Data Factory | Azure Synapse Analytics |
| --- | --- | --- |
| **Data sharing** | Data can be shared across different data factories | Not supported |
| **Solution templates** | Solution templates are provided with the Azure Data Factory template gallery | Solution templates are provided in the Synapse Workspace Knowledge center |
| **Integration runtime cross region flows** | Cross region data flows are supported | Not supported |
| **Monitor data** | Data monitoring is integrated with Azure Monitor | Diagnostic logs are available in Azure Monitor |
| **Monitor Spark Jobs for data flow** | Not supported | Spark Jobs can be monitored for data flow by using Synapse Spark pools |

Azure Synapse Analytics is an ideal solution for many other scenarios. Consider the following options:

* **Consider variety of data sources**. When you have various data sources that use Azure Synapse Analytics for code-free ETL and data flow activities.
* **Consider Machine Learning**. When you need to implement Machine Learning solutions by using Apache Spark, you can use Azure Synapse Analytics for built-in support for Azure Machine Learning.
* **Consider data lake integration**. When you have existing data stored on a data lake and need integration with Azure Data Lake and other input sources, Azure Synapse Analytics provides seamless integration between the two components.
* **Consider real-time analytics**. When you require real-time analytics, you can use features like Azure Synapse Link to analyze data in real-time and offer insights.

---

> **Context**: Module (3/3): Design data integration

### Unit (6/9): Design strategies for hot, warm, and cold data paths

[Read in English](#)

# Design strategies for hot, warm, and cold data paths

Traditionally, data was stored on-premises. No consideration was made about how the data was to be used. In the cloud, data can be stored based on access, lifecycle, and other compliance requirements. In this unit, we examine hot, warm, and cold data paths, and consider options for storing and computing the data.

### Warm data path

A warm data path supports analyzing data as it flows through the system. The data stream is processed in near real time. The data is saved to the warm storage, and pushed to the analytics clients.

* The Azure platform provides many options for processing the events, and [Azure Stream Analytics](/en-us/azure/stream-analytics/stream-analytics-introduction) is a popular choice.
* Stream Analytics can execute complex analysis at scale for tumbling, sliding, and hopping windows. The service supports running stream aggregations and joining external data sources. For complex processing, performance can be extended by cascading multiple instances of Azure Event Hubs, Stream Analytics jobs, and Azure functions.
* Warm storage can be implemented with various services on the Azure platform, such as Azure SQL Database and Azure Cosmos DB.

#### Business scenario

Let's explore a common scenario for IoT device data aggregation. The devices might send data, but not produce any results or analysis data. This situation highlights a common challenge: trying to extract insight out of IoT data. The data you're looking for isn't available in the data you receive. You need to infer utilization by combining the data you receive with other sources of data. Then, you apply rules to determine whether the machine is producing results. Also, the rules might change from company to company, when they have different expectations for analysis or results.

### Cold data path

The warm data path is where stream processing occurs to discover patterns over time. However, you might need to calculate utilization over some time period in the past. You also might require different pivots and aggregations, and need to merge these results with the warm path results to present a unified view to the user. A cold data path can help accomplish these tasks.

* A cold data path consists of a batch layer and serving layers that provide a long-term view of the system.
* The batch layer creates precalculated aggregate views to enable fast query responses over long periods. The Azure platform provides diverse technology options for this layer.
* The cold path includes a long-term data store for the solution, and Azure Storage is a common approach. Azure Storage includes Azure Blobs (objects), Azure Data Lake Storage Gen2, Azure Files, Azure Queues, and Azure Tables.
* Cold storage can be either Blobs, Data Lake Storage Gen2, Azure Tables, or a combination.
* To store massive amounts of unstructured data, the best options are Blob Storage, Azure Files, or Azure Data Lake Storage Gen2. Cold path storage is ideal for original messages that contain unprocessed data received by IoT applications.

#### Business scenario

Examine the scenario where you need to build machine learning models for Tailwind Traders website interactions over time. You need to automate data movement and conduct data transformations. In this scenario, Azure Data Factory is a great solution for creating the batch views on the serving layer of the cold path to fulfill these requirements. It's a cloud-based managed data integration service that allows you to create data-driven workflows in the cloud for orchestrating and automating data movement and data transformation. It can process and transform the data by using services such as Azure HDInsight Hadoop, Apache Spark, and Azure Databricks. You can build machine learning models and consume them with the analytics clients.

### Hot data path

A hot data path is typically used for processing or displaying data in real time. This path is employed for real-time alerting and streaming operations. A hot path is where latency-sensitive data results need to be ready in seconds or less, and where data flows for rapid consumption by analytics clients.

#### Business scenario

Tailwind Traders wants to implement data analysis for its customer portal. They need to collect streaming data and provide real-time alerts to administrators, customer assistants, and portal users. The hot path is ideal for this scenario. Data can be collected as it's entered or displayed. The data can be delivered in near real time to administrators for quick analysis and follow-up action.

### Compare data paths

The following table compares scenarios for the three path solutions. Review the scenarios and consider which solutions are required for Tailwind Traders.

| Scenario | Path solution |
| --- | --- |
| *Flexible support for data requirements that change frequently. Enable processing or displaying data in real time*. | **Hot** data path |
| *Support rarely used data, such as data stored for compliance or legal reasons. Enable consumption of data for long term analytics and batch processing*. | **Cold** data path |
| *Store or display a recent subset of data. Enable consumption of data for small analytical and batch processing*. | **Warm** data path |

---

> **Context**: Module (3/3): Design data integration

### Unit (7/9): Design an Azure Stream Analytics solution for data analysis

[Read in English](#)

# Design an Azure Stream Analytics solution for data analysis

The process of consuming data streams, analyzing them, and deriving actionable insights is called *stream processing*. [Azure Stream Analytics](/en-us/azure/stream-analytics/stream-analytics-introduction) is a fully managed (PaaS offering), real-time analytics and complex event-processing engine. It offers the possibility to perform real-time analytics on multiple streams of data from sources like IoT device data, sensors, clickstreams, and social media feeds.

### Things to know about Azure Stream Analytics

Azure Stream Analytics works on the following concepts:

* **Data streams**: Data streams are continuous data generated by applications, IoT devices, or sensors. The data streams are analyzed and actionable insights are extracted. Some examples are monitoring data streams from industrial and manufacturing equipment and monitoring water pipeline data by utility providers. Data streams help us understand change over time.
* **Event processing**: Event processing refers to consumption and analysis of a continuous data stream to extract actionable insights from the events happening within that stream. An example is how a car passing through a tollbooth should include temporal information like a timestamp that indicates when the event occurred.

Important

Azure Stream Analytics supports processing events in three data formats: CSV, JSON, and Avro.

The following illustration shows the Stream Analytics pipeline, and how data is ingested, analyzed, and sent for presentation or action.

![Diagram that shows the Stream Analytics pipeline, and how data is ingested, analyzed, and sent for presentation or action.](https://learn.microsoft.com/en-us/training/wwl-azure/design-data-integration/media/stream-analytics-end-to-end-pipeline.png)

#### Key features

Stream Analytics ingests data from Azure Event Hubs (including Azure Event Hubs from Apache Kafka), Azure IoT Hub, or Azure Blob Storage. The query, which is based on SQL query language, can be used to easily filter, sort, aggregate, and join streaming data over a period. You can also extend this SQL language with JavaScript and C# user-defined functions (UDFs).

An Azure Stream Analytics job consists of an input, query, and an output. You can do the following tasks with the job output:

* Route data to storage systems like Azure Blob Storage, Azure SQL Database, Azure Data Lake Store, and Azure Cosmos DB.
* Send data to Power BI for real-time visualization.
* Store data in a Data Warehouse service like Azure Synapse Analytics to train a machine learning model based on historical data or perform batch analytics.
* Trigger custom downstream workflows by sending the data to services like Azure Functions, Azure Service Bus Topics, or Azure Queues.

#### Business scenario

Tailwind Traders is using digital transformation for their applications and services to help with the growth of the company. They need to support accessing, storing, and analyzing sensor data from the GPS on their delivery trucks that are on the road delivering goods. You're looking for a solution to provide real time analytics on GPS streaming data from the trucks to enable administrators to make decisions in real time. On further analysis, you learn that the team would like this data present in an existing Power BI visualization dashboard. Azure Stream Analytics can help fulfill the requirements of this scenario.

Azure Stream Analytics is an ideal solution for other common enterprise data requirements. Consider the following scenarios:

| Requirement | Description |
| --- | --- |
| *Analyze real-time telemetry streams from IoT devices*. | Gather real-time sensor data in Azure Stream Analytics by building automation systems that relay temperature, humidity, fan runtimes. You can make adjustments to maintain optimum building temperature and reduce costs. |
| *Build web logs and clickstream analytics*. | A consumer goods retailer can offer real-time product suggestions to users based on e-commerce analytics. |
| *Create geospatial analytics*. | Prepare analytics for geospatial data sources like sensors, social media, satellite imagery, and mobile devices. You can predict extreme weather events like wildfires and hurricanes to help airlines with routing. You can send out mobile alerts to customers for adverse weather conditions based on their geolocation. |
| *Execute remote monitoring and predictive maintenance of high value assets*. | Monitor high value assets such as Industrial equipment by gathering operational data in Azure Stream Analytics. You can maximize the useful life of your equipment through predictive maintenance. Data gathered from electrical power transformers is utility companies to avoid disruption of operation. |
| *Perform real-time analytics on point of sale data*. | Detect fraudulent credit card transactions, and identify suspicious activity at point of sale. You can spot unusually large transactions or unusual location activity based on the credit card holder's contact information. Alert triggers can be set up on data gathered in Azure Stream Analytics. |

In the Tailwind Traders scenario, we can apply Azure Stream Analytics to visualize real-time locations of the trucks through Power BI. For management decisions on analytical workloads, data can be stored in a data warehouse like Azure Cosmos DB or Azure Data Lake for future analysis.

### Things to consider when using Azure Stream Analytics

Azure Stream Analytics can be a valuable component in your data integration plan for Tailwind Traders. Review the following benefits of the service.

* **Consider provisioning requirements**. Azure Stream Analytics is a fully managed service. It's offered as a PaaS (Platform as a Service) offering, so there's no overhead of provisioning any hardware or infrastructure. Azure Stream Analytics fully manages your job, so you can focus on your business logic and not on the infrastructure.
* **Consider costs**. Stream Analytics is low cost. Billing is done by Streaming Units (SUs) consumed that represents the amount of CPU and memory resources allocated. Scaling up and down are based on business needs, which can also lower costs. No maintenance charges are involved.
* **Consider implementation**. You can run Azure Stream Analytics in the cloud for large-scale analytics. For ultra-low latency analytics, run Stream Analytics on IoT Edge or Azure Stack.
* **Consider performance**. Stream Analytics offers reliable performance guarantees. It supports higher performance by partitioning, which allows complex queries to be parallelized and executed on multiple streaming nodes. Stream Analytics can process millions of events every second. It can deliver results with ultra-low latencies.
* **Consider security**. Stream Analytics encrypts all incoming and outgoing communications and supports TLS 1.2. Built-in checkpoints are also encrypted. Stream Analytics doesn't store the incoming data because all processing is done in-memory.

---

> **Context**: Module (3/3): Design data integration

### Unit (8/9): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders has several workloads that are being migrated to Azure. It's important the data solutions are designed to handle the ingestion, processing, and analysis of data based on the following requirements:

* **Manufacturing data.** The company has been storing manufacturing logs that are collected from the assembly line. You want to analyze these logs to gain insights into material behavior and quality assurance. To analyze these logs, you need to use reference data, such as material information, chemical information, and origin information that's in an on-premises data store. You want to utilize this data from the on-premises data store, combine it with other log data that it has in a cloud data store, and run stored procedures on the data to gain insights.
* **Real-time data.** Tailwind Traders needs real-time data ingestion and storage for multiple data sources like their websites, point of sale systems, and social media sites. You need a solution to analyze this data and provide useful insights to the CEO.
* **Historical company data.** The company is required to store 5 TB of company data for legal reasons. This data is rarely used or referenced, but it must not be deleted. You need a cost effective method for storing this data.

### Answer the following questions

Choose the best response for each question.

1.

Which Azure solution fulfills the manufacturing data requirements?

Azure Databricks

Azure Data Factory

Azure Data Lake

2.

Which Azure solution provides real-time data ingestion and storage of multiple data sources?

Azure Databricks

Azure Blob Storage

Azure Data Lake

3.

Based on the historical company data requirements, what's the appropriate solution?

Cold storage

Hot storage

Warm storage

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/3): Design data integration

### Unit (9/9): Summary and resources

[Read in English](#)

# Summary and resources

In this module, you learned about Azure data integration and data analysis solutions. You explored integration and analytics options offered by Azure Data Factory, Azure Data Lake, Azure Databricks, and Azure Synapse Analytics. You discovered how to optimize your strategy for hot, warm, and cold data paths. You reviewed how to design an Azure Stream Analytics solution for data analysis.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* As an Azure solution architect, I'm looking to design a data integration solution. What are my options within Azure and the use cases for them?
* Explain the key differences between Azure data integration services and Azure data analytics services. Provide two real-world examples for each service, focusing on scenarios where they would be most effectively applied?
* I'm an Azure Solution Architect tasked with designing a data integration solution that handles both batch and real-time data. We need to integrate data from SQL databases, NoSQL stores, and IoT streams into a central data warehouse and a data lake for analytics. The solution must support high-volume data transfers and complex transformations while adhering to strict compliance and security standards. What services would you recommend, and what are the typical use cases for each?

## Learn more with Azure documentation

* Read about [Azure Data Factory](https://azure.microsoft.com/services/data-factory/).
* Read about [Azure Databricks](https://azure.microsoft.com/services/databricks/).
* Read about [Azure Data Lake](https://azure.microsoft.com/solutions/data-lake/).
* Examine the [Azure Synapse SQL architecture](/en-us/azure/synapse-analytics/sql/overview-architecture).
* Get an [overview of Azure Synapse Link for Azure Cosmos DB](/en-us/azure/cosmos-db/synapse-link).
* Understand [Analytics end-to-end with Azure Synapse](/en-us/azure/architecture/example-scenario/dataplate2e/data-platform-end-to-end?tabs=portal).
* Understand [Transact-SQL features supported in Azure Synapse SQL](/en-us/azure/synapse-analytics/sql/overview-features).
* Understand [stream processing](/en-us/training/modules/ingest-data-streams-with-azure-stream-analytics/2-understand-stream-processing).
* Get an [overview of Azure Stream Analytics Cluster](/en-us/azure/stream-analytics/cluster-overview).

## Learn more with self-paced training

* Use [data integration at scale with Azure Data Factory](/en-us/training/paths/data-integration-scale-azure-data-factory).
* Discover [Azure database and analytics services](/en-us/training/modules/azure-database-fundamentals).
* Review [concepts of data analytics](/en-us/training/modules/explore-concepts-of-data-analytics).
* Work with [data streams by using Azure Stream Analytics](/en-us/training/modules/introduction-to-data-streaming).

## Learn more with optional hands-on exercises

* Explore [Azure Databricks (interactive exercise)](/en-us/training/modules/describe-azure-databricks). *This module requires an Azure subscription with administrative access permissions*.
* Explore [Azure Synapse Analytics (interactive exercise)](/en-us/training/modules/introduction-azure-synapse-analytics). *This module requires an Azure subscription with administrative access permissions*.

---

