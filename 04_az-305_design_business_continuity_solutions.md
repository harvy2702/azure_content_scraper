# Learning Path: AZ-305: Design business continuity solutions

Source: https://learn.microsoft.com/en-us/training/paths/design-business-continuity-solutions/

## Table of Contents

- [Module (1/2): Describe high availability and disaster recovery strategies](#module-12-describe-high-availability-and-disaster-recovery-strategies)
  - [Unit (1/9): Introduction](#unit-19-introduction)
  - [Unit (2/9): Describe recovery time objective and recovery point objective](#unit-29-describe-recovery-time-objective-and-recovery-point-objective)
  - [Unit (3/9): Explore high availability and disaster recovery options](#unit-39-explore-high-availability-and-disaster-recovery-options)
  - [Unit (4/9): Describe Azure high availability and disaster recovery  features for Azure Virtual Machines](#unit-49-describe-azure-high-availability-and-disaster-recovery-features-for-azure-virtual-machines)
  - [Unit (5/9): Describe high availability and disaster recovery for PaaS deployments](#unit-59-describe-high-availability-and-disaster-recovery-for-paas-deployments)
  - [Unit (6/9): Explore high availability and disaster recovery solution for IaaS](#unit-69-explore-high-availability-and-disaster-recovery-solution-for-iaas)
  - [Unit (7/9): Describe hybrid solutions](#unit-79-describe-hybrid-solutions)
  - [Unit (8/9): Module assessment](#unit-89-module-assessment)
  - [Unit (9/9): Summary](#unit-99-summary)
- [Module (2/2): Design a solution for backup and disaster recovery](#module-22-design-a-solution-for-backup-and-disaster-recovery)
  - [Unit (1/10): Introduction](#unit-110-introduction)
  - [Unit (2/10): Design for backup and recovery](#unit-210-design-for-backup-and-recovery)
  - [Unit (3/10): Design for Azure Backup](#unit-310-design-for-azure-backup)
  - [Unit (4/10): Design for Azure blob backup and recovery](#unit-410-design-for-azure-blob-backup-and-recovery)
  - [Unit (5/10): Design for Azure files backup and recovery](#unit-510-design-for-azure-files-backup-and-recovery)
  - [Unit (6/10): Design for Azure virtual machine backup and recovery](#unit-610-design-for-azure-virtual-machine-backup-and-recovery)
  - [Unit (7/10): Design for Azure SQL backup and recovery](#unit-710-design-for-azure-sql-backup-and-recovery)
  - [Unit (8/10): Design for Azure Site Recovery](#unit-810-design-for-azure-site-recovery)
  - [Unit (9/10): Module assessment](#unit-910-module-assessment)
  - [Unit (10/10): Summary and resources](#unit-1010-summary-and-resources)

---


## Module (1/2): Describe high availability and disaster recovery strategies

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (1/9): Introduction

[Read in English](#)

# Introduction

Implementing High Availability and Disaster Recovery (HADR) solutions for a database platform involves more than just deploying a feature. It's crucial to understand the reasons behind your choices and the strategies you're implementing.

For example, if you need to set up HADR for a virtual machine, do you know how much time you have to bring everything back online if there's a problem? Are you aware of the available options in SQL Server and the reasons for choosing one over another?

By the end of this module, you'll have a solid foundation to implement HADR solutions in Azure.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (2/9): Describe recovery time objective and recovery point objective

[Read in English](#)

# Describe recovery time objective and recovery point objective

Understanding recovery time and recovery point objectives are crucial to your high availability and disaster recovery (HADR) plan as they're the foundation for any availability solution.

## Recovery Time Objective

Recovery Time Objective (RTO) is the maximum amount of time available to bring resources online after an outage or problem. If that process takes longer than the RTO, there could be consequences such as financial penalties, work not able to be done, and so on. RTO can be specified for the whole solution, which includes all resources, and for individual components such as SQL Server instances and databases.

## Recovery Point Objective

Recovery Point Objective (RPO) is the point in time to which a database should be recovered and equates to the maximum amount of data loss that the business is willing to accept. For example, suppose an IaaS VM containing SQL Server experiences an outage at 10:00 AM and the databases within the SQL Server instance have an RPO of 15 minutes. No matter what feature or technology is used to bring back that instance and its databases, the expectation is that there will be at most 15 minutes worth of data lost. That means the database can be restored to 9:45 AM or later to ensure minimal to no data loss meeting that stated RPO. There may be factors that determine if that RPO is achievable.

## Defining Recovery Time and Recovery Point Objectives

RTOs (Recovery Time Objectives) and RPOs (Recovery Point Objectives) are driven by business requirements and many technological factors, including the skills of administrators. While businesses may desire no downtime or zero data loss, this is often unrealistic. Determining RTO and RPO should involve open discussions among all parties.

Understanding the cost of downtime is crucial for defining RTO and RPO. For example, if downtime costs the business $10,000 per hour or results in fines, this helps in setting realistic objectives. The investment in a High Availability and Disaster Recovery (HADR) solution should be proportional to the cost of downtime. If a solution prevents hours or days of downtime, it justifies its cost.

RTO should be defined at both the component level (for example, SQL Server) and the entire application architecture. The overall RTO is determined by the slowest component to recover. For instance, if SQL Server recovers in five minutes but application servers take 20 minutes, the overall RTO is 20 minutes.

RPO focuses on data and influences the design of HADR solutions and administrative policies. Features used must support the defined RTO and RPO. For example, if transaction log backups are scheduled every 30 minutes but the RPO is 15 minutes, the database can only be recovered to the last backup, which could be 30 minutes old. Regularly testing backups ensures their reliability.

The choice of solutions, such as Always On Availability Groups (AG) or Failover Cluster Instances (FCI), affects RTO and RPO. Depending on configuration, IaaS or PaaS solutions may not automatically fail over, leading to longer downtime. If RTO and RPO are unrealistic, they must be adjusted. For example, if a backup takes three hours to copy but the RTO is two hours, the RTO is missed.

RTOs and RPOs should be defined for both High Availability (HA) and Disaster Recovery (DR). HA events are localized and easier to recover from, such as an AG failing over within an Azure region, potentially taking seconds. DR involves bringing up a new data center, which can take hours or longer, hence separate RTOs and RPOs.

All RTOs and RPOs should be documented and periodically revised. Once documented, appropriate technologies and features can be considered for the architecture.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (3/9): Explore high availability and disaster recovery options

[Read in English](#)

# Explore high availability and disaster recovery options

To envision a solution for virtual machines (VMs), you must first understand the availability options for IaaS-based deployments.

## Infrastructure-as-a-Service versus Platform-as-a-Service

When it comes to availability, the choice of IaaS or PaaS makes a difference. With IaaS, you have a virtual machine, which means there's an operating system with an installation of SQL Server. The administrator or group responsible for SQL Server would have a choice of high availability and disaster recovery (HADR) solutions and a great deal of control over what how that solution was configured.

With PaaS-based deployments such as Azure SQL Database, the HADR solutions are built into the feature and often just need to be enabled. There are minimal options that can be configured.

Because of these differences, the choice of IaaS or PaaS may influence the final design of your HADR solution.

## SQL Server HADR Features for Azure Virtual Machine

When using IaaS, you can use the features provided by SQL Server to increase availability. In some cases, they can be combined with Azure-level features to increase availability even further.

The following table shows the solutions available in SQL Server:

| **Feature Name** | **Protects** |
| --- | --- |
| Always On Failover Cluster Instance (FCI) | Instance |
| Always On Availability Group (AG) | Database |
| Log Shipping | Database |

An instance of SQL Server is the entire installation of SQL Server (binaries, all the objects inside the instance including things like logins, SQL Server Agent jobs, and databases). Instance-level protection means that the entire instance is accounted for in the availability feature.

A database in SQL Server contains the data that end users and applications use. There are system databases that SQL Server relies on, and databases created for use by end users and applications. An instance of SQL Server always has its own system databases. Database-level protection means that anything that is in the database, or is captured in the transaction log for a user or application database, is accounted for as part of the availability feature. Anything that exists outside of the database or that isn't captured as part of the transaction log such as SQL Server Agent jobs and linked servers must be manually dealt with to ensure the destination server can function like the primary if there's a planned or unplanned failover event.

Both FCIs and AGs require an underlying cluster mechanism. For SQL Server deployments running on Windows Server, it's a Windows Server Failover Cluster (WSFC) and for Linux it's Pacemaker.

## Always On Failover Cluster Instances

An FCI is configured when SQL Server is installed. A standalone instance of SQL Server can't be converted to an FCI. The FCI is assigned a unique name and an IP address that is different from the underlying servers, or nodes, participating in the cluster. The name and IP address must also be different from the underlying cluster mechanism. Applications and end users would use the unique name of the FCI for access. This abstraction enables applications to not have to know where the instance is running. One major difference between Azure-based FCIs versus on-premises FCIs, is that for Azure, an internal load balancer (ILB) is required. The ILB is used to help ensure applications and end users can connect to the FCIâs unique name.

When an FCI fails over to another node of a cluster, whether it's initiated manually or happens due to a problem, the entire instance restarts on another node. That means the failover process is a full stop and start of SQL Server. Any applications or end users connected to the FCI is disconnected during failover and only applications that can handle and recover from this interruption can reconnect automatically.

When the instance starts up on the other node, it undergoes the recovery process. The Failover Cluster Instance (FCI) is consistent up to the point of failure, ensuring no data loss. Any transactions that need to be rolled back is handled during recovery. Since this is instance-level protection, all necessary components (logins, SQL Server Agent jobs, etc.) are already in place, allowing business operations to resume as usual once the databases are ready.

FCIs require one copy of a database, but that is also its single point of failure. To ensure another node can access the database, FCIs require some form of shared storage. For Windows Server-based architectures, this can be achieved via an Azure Premium File Share, iSCSI, Azure Shared Disk, Storage Spaces Direct (S2D), or a supported third-party solution like SIOS DataKeeper. FCIs using Standard Edition of SQL Server can have up to two nodes. FCIs also require the use of Active Directory Domain Services (AD DS) and Domain Name Services (DNS), so that means AD DS and DNS must be implemented somewhere in Azure for an FCI to work.

In Windows Server, FCIs can use storage replica to create a native disaster recovery solution for FCIs without having to use another feature such as log shipping or AGs.

## Always On availability groups

Availability Groups (AGs) were introduced in SQL Server 2012 Enterprise Edition and are available in Standard Edition starting with SQL Server 2016. In Standard Edition, an AG can contain one database, while in Enterprise Edition, it can have multiple databases. Although AGs share some similarities with Failover Cluster Instances (FCIs), they're different in many ways.

The main difference is that AGs provide database-level protection. The primary replica in an AG contains the read/write databases, while the secondary replica receives transactions from the primary to stay synchronized. Data movement can be synchronous or asynchronous. In Standard Edition, an AG can have up to two replicas (one primary, one secondary), whereas Enterprise Edition supports up to nine replicas (one primary, eight secondary). Secondary replicas are initialized from a database backup or through automatic seeding, which streams the backup to the secondary replica.

AGs use a listener for abstraction, which functions like the unique name assigned to an FCI and has its own name and IP address. Applications and end users can connect using the listener, but direct connections to the instance are also possible. In Enterprise Edition, secondary replicas can be configured for read-only access and used for tasks like database consistency checks (DBCCs) and backups.

AGs offer quicker failover times compared to FCIs and don't require shared storage. Each replica has its own copy of the data, increasing the total number of database copies and overall storage costs. For example, if the primary replica's data footprint is 1 TB, each replica will also have 1 TB of data, requiring 5 TB of space for five replicas.

Objects outside the database or not captured in the transaction log must be manually created on any new primary replica. Examples include SQL Server Agent jobs, instance-level logins, and linked servers. Using Windows authentication or contained databases with AGs can simplify access.

Organizations may face challenges implementing highly available architectures and might only need the high availability provided by the Azure platform or a PaaS solution like Azure SQL Managed Instance. Before exploring Azure platform solutions, it's essential to know about another SQL Server feature: log shipping.

## Log shipping

Log shipping has been a fundamental feature of SQL Server since its early days. It's based on backup, copy, and restore, making it one of the simplest methods for achieving High Availability and Disaster Recovery (HADR). While primarily used for disaster recovery, log shipping can also enhance local availability.

Like Availability Groups (AGs), log shipping provides database-level protection, meaning you must account for SQL Server Agent jobs, linked servers, instance-level logins, and other objects. Unlike AGs, log shipping doesn't offer native abstraction, so switching to another server requires tolerating a name change. This can be mitigated using methods like DNS aliases configured at the network layer.

The log shipping process is straightforward: take a full backup of the source database on the primary server, restore it in a loading state (STANDBY or NORECOVERY) on a secondary server, known as a warm standby. This new copy is called the secondary database. SQL Server then automatically backs up the primary database's transaction log, copies the backup to the standby server, and restores it onto the standby.

In addition to SQL Server HADR features, there are Azure features that can enhance IaaS availability.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (4/9): Describe Azure high availability and disaster recovery  features for Azure Virtual Machines

[Read in English](#)

# Describe Azure high availability and disaster recovery features for Azure Virtual Machines

Azure provides three main options to enhance availability for IaaS deployments:

* Availability Sets
* Availability Zones
* Azure Site Recovery

All three of these options are external to the virtual machine (VM) and don't know what kind of workload is running inside of it.

## Availability sets

Availability sets provide uptime against Azure-related maintenance and single points of failure in a single data center. This was one of the first availability features introduced into the Azure platform, and effectively it can be thought of as anti-affinity rules for your VMs. This means if you had two SQL Server VMs in an availability set or log shipping pair, they would be guaranteed to never run on the same physical server.

![Fault Domains and Update Domains](https://learn.microsoft.com/en-us/training/wwl-data-ai/describe-high-availability-disaster-recovery-strategies/media/module-77-high-availability-final-01.png)

Availability sets in Azure are designed to enhance the reliability and availability of virtual machines by separating them into fault domains and update domains. Fault domains are groups of servers within a data center that share the same power source and network. Each data center can have up to three fault domains, labeled as *FD 0, 1, and 2* in the image. Update domains, indicated by UD in the image, represent groups of virtual machines and their underlying physical hardware that can be rebooted simultaneously. By distributing virtual machines across different update domains, Azure ensures that updates and maintenance activities don't affect all instances at once, thereby maintaining service continuity.

Availability sets and zones don't protect against in-guest failures, such as an OS or RDBMS crash; which is why you need to implement other solutions such as AGs or FCIs to ensure you meet RTOs and RPOs. Both availability sets and zones are designed to limit the impact of environmental problems at the Azure level such as datacenter failure, physical hardware failure, network outages, and power interruptions.

For a multi-tier application, you should put each tier of the application into its own availability set. For example, if you were building a web application that has a SQL Server backend along with Active Directory Domain Services (AD DS), you would create an availability set for each tier (web, database, and AD DS).

Availability sets aren't the only way to separate IaaS VMs. Azure also provides Availability Zones, but the two can't be combined. You can pick one or the other.

## Availability zones

Availability zones account for data center-level failure in Azure. Each Azure region consists of many data centers with low latency network connections between them. When you deploy VM resources in a region that supports Availability Zones, you have the option to deploy those resources into Zone 1, 2, or 3. A zone is a unique physical location, that is, a data center, within an Azure region.

Zone numbers are logical representations. For example, if two Azure subscribers both deploy a VM into Zone 1 in their own subscriptions, that doesn't mean those VMs exist in the same physical Azure data center. Additionally, because of the distance there can be some extra latency introduced into zonal deployments. You should test the latency between your VMs to ensure that the latency meets performance targets. In most cases round-trip latency will be less than 1 millisecond, which supports synchronous data movement in features like availability groups. You can also deploy Azure SQL Database into Availability Zones.

## Azure Site Recovery

Azure Site Recovery provides enhanced availability for VMs at the Azure level and can work with VMs hosting SQL Server. Azure Site Recovery replicates a VM from one Azure region to another to create a disaster recovery solution for that VM. As noted earlier, this feature doesn't know that SQL Server is running in the VM and knows nothing about transactions. While Azure Site Recovery may meet RTO, it may not meet RPO since it isn't accounting for where data is inside SQL Server. Azure Site Recovery has a stated monthly RTO of two hours. While most database professionals may prefer to use a database-based method for disaster recovery, Azure Site Recovery works well if it meets your RTO and RPO needs.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (5/9): Describe high availability and disaster recovery for PaaS deployments

[Read in English](#)

# Describe high availability and disaster recovery for PaaS deployments

PaaS is different when it comes to availability; you can only configure the options that Azure provides.

For the SQL Server-based options of Azure SQL Database and Azure SQL Managed Instance, the options are active geo-replication (Azure SQL Database only) and auto-failover groups (Azure SQL Database or Azure SQL Managed Instance).

Azure SQL Database has a service level agreement, which guarantees availability of 99.99, meaning nearly no downtime should be encountered. If a node-level problem happens such as hardware failure, a built-in failover mechanism kicks in. All transactional changes to the database are written synchronously to storage upon commit. If a node-level interruption occurs, the database server automatically creates a new node and attaches the data storage.

From an application standpoint, you need to code the necessary retry logic because all connections are dropped as part of spinning up the new node and any in flight transactions are lost. This process is considered a best practice for any cloud application, as they should be designed to handle transient failures.

Azure SQL Database and Azure SQL Managed Instance offer the option to create read replicas. These replicas can be used for activities such as reporting, which helps offload work from the primary database. Additionally, read replicas enhance availability by being located in different regions, ensuring that your data remains accessible even if one region experiences issue.

## Database availability

In Azure SQL Database and Azure SQL Managed Instance, you can't set a database state to `OFFLINE` or `EMERGENCY`. If you think about it, `OFFLINE` doesn't make sense, because you can't attach databases. Because you can't use `EMERGENCY`, you can't do emergency mode repair, but you shouldn't have to because Azure manages and maintains the service. Other capabilities, like `RESTRICTED_USER` and dedicated admin connection (DAC), are allowed in Azure SQL Database.

Accelerated Database Recovery (ADR) is built into the engine. With ADR, the transaction log is aggressively truncated and a persisted version store (PVS) is used. This technology allows you to perform a transaction rollback instantly, solving a well-known problem with long-running transactions. It also allows Azure SQL to recover databases quickly.

In Azure SQL Database and Azure SQL Managed Instance, ADR greatly increases general database availability. It's a significant factor in the SLA. For these reasons, ADR is on by default and can't be turned off.

## Database consistency

As you learned in the beginning of this module, multiple copies of your data and backups exist both locally and across regions. Regularly, backup and restore integrity checks run. Detection for *lost write* and *stale read* is also in place. You can run `DBCC CHECKDB` (no repair), and `CHECKSUM` is on by default. In the back end, automatic page repair occurs when possible, and there's data integrity error alert monitoring. If there's no impact, repair without notification occurs. If there's an impact, proactive notification is provided.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (6/9): Explore high availability and disaster recovery solution for IaaS

[Read in English](#)

# Explore high availability and disaster recovery solution for IaaS

There are many different combinations of features that could be deployed in Azure for IaaS. This section covers five common examples of SQL Server high availability and disaster recovery (HADR) architectures in Azure.

## Single Region High Availability Example 1 â Always On availability groups

If you only need high availability and not disaster recovery, configuring an (availability group) AG is one of the most ubiquitous methods no matter where you're using SQL Server. The following image is an example of what one possible AG in a single region could look like.

![An Availability Group in a single region](https://learn.microsoft.com/en-us/training/wwl-data-ai/describe-high-availability-disaster-recovery-strategies/media/module-77-high-availability-final-02.png)

Why is this architecture worth considering?

* This architecture protects data by having more than one copy on different virtual machines (VMs).
* This architecture allows you to meet recovery time objective (RTO) and recovery point objective (RPO) with minimal-to-no data loss if implemented properly.
* This architecture provides an easy, standardized method for applications to access both primary and secondary replicas.
* This architecture provides enhanced availability during patching scenarios.
* This architecture needs no shared storage, so there's less complication than when using a failover cluster instance (FCI).

## Single Region High Availability Example 2 â Always On Failover Cluster Instance

Until AGs were introduced, FCIs were the most popular way to implement SQL Server high availability. FCIs, however, were designed when physical deployments were dominant. In a virtualized world, FCIs don't provide many of the same protections in the way they would on physical hardware because it's rare for a VM to have a problem. FCIs were designed to protect against things like network card failure or disk failure, both of which would likely not happen in Azure.

Having said that, FCIs do have a place in Azure. They work, and as long as you have the right expectations about what is and isn't provided, an FCI is a perfectly acceptable solution. The following image shows a high-level view of what an FCI deployment looks like when using Storage Spaces Direct.

![A FCI deployment using Storage Spaces Direct](https://learn.microsoft.com/en-us/training/wwl-data-ai/describe-high-availability-disaster-recovery-strategies/media/module-77-high-availability-final-03.png)

Why is this architecture worth considering?

* FCIs are still a popular availability solution.
* The shared storage story is improving with feature like Azure Shared Disk.
* This architecture meets most RTO and RPO for HA (although DR isn't handled).
* This architecture provides an easy, standardized method for applications to access the clustered instance of SQL Server.
* This architecture provides enhanced availability during patching scenarios.

## Disaster Recovery Example 1 â Multi-Region or Hybrid Always On availability group

If you're using AGs, one option is to configure the AG across multiple Azure regions or potentially as a hybrid architecture. This means that all nodes which contain the replicas participate in the same WSFC. This assumes good network connectivity, especially if this is a hybrid configuration. One of the biggest considerations would be the witness resource for the WSFC. This architecture would require AD DS and DNS to be available in every region and potentially on premises as well if this is a hybrid solution. The following image shows what a single AG configured over two locations looks like using Windows Server.

![A single AG configured over two locations](https://learn.microsoft.com/en-us/training/wwl-data-ai/describe-high-availability-disaster-recovery-strategies/media/module-77-high-availability-final-04.png)

Why is this architecture worth considering?

* This architecture is a proven solution; it's no different than having two data centers today in an AG topology.
* This architecture works with Standard and Enterprise editions of SQL Server.
* AGs naturally provide redundancy with extra copies of data.
* This architecture makes use of one feature that provides both HA and D/R

## Disaster Recovery Example 2 âDistributed availability group

A distributed AG is an Enterprise Edition only feature introduced in SQL Server 2016. It's different than a traditional AG. Instead of having one underlying WSFC where all of nodes contain replicas participating in one AG as described in the previous example, a distributed AG is made up of multiple AGs. The primary replica containing the read/write database is known as the global primary. The primary of the second AG is known as a forwarder and keeps the secondary replica of that AG in sync. In essence, this is an AG of AGs.

This architecture makes it easier to deal with things like quorum since each cluster would maintain its own quorum, meaning it also has its own witness. A distributed AG would work whether you're using Azure for all resources, or if you're using a hybrid architecture.

The following image shows an example distributed AG configuration. There are two WSFCs. Imagine each is in a different Azure region or one is on premises and the other is in Azure. Each WSFC has an AG with two replicas. The global primary in AG 1 is keeping the secondary of replica of AG 1 synchronized as well as the forwarder, which also is the primary of AG 2. That replica keeps the secondary replica of AG 2 synchronized.

![An example distributed AG configuration](https://learn.microsoft.com/en-us/training/wwl-data-ai/describe-high-availability-disaster-recovery-strategies/media/module-77-high-availability-final-05.png)

Why is this architecture worth considering?

* This architecture separates out the WSFC as a single point of failure if all nodes lose communication
* In this architecture, one primary isn't synchronizing all secondary replicas.
* This architecture can provide failing back from one location to another.

## Disaster Recovery Example 3 â Log shipping

Log shipping is one of the oldest HADR methods for configuring disaster recovery for SQL Server. As described, the unit of measurement is the transaction log backup. Unless the switch to a warm standby is planned to ensure no data loss, data loss will most likely occur. When it comes to disaster recovery, it's always best to assume some data loss even if minimal. The following image shows an example log shipping topology.

![Configuration showing backup, copy, & restore jobs](https://learn.microsoft.com/en-us/training/wwl-data-ai/describe-high-availability-disaster-recovery-strategies/media/module-77-high-availability-final-06.png)

Why is this architecture worth considering?

* Log shipping is a tried-and-true feature that has been around for over 20 years
* Log shipping is easy to deploy and administer since it's based on backup and restore.
* Log shipping is tolerant of networks that aren't robust.
* Log shipping meets most RTO and RPO goals for DR.
* Log shipping is a good way to protect FCIs.

## Disaster Recovery Example 4 â Azure Site Recovery

For those who don't want to implement a SQL Server-based disaster solution, Azure Site Recovery is a potential option. However, most data professionals prefer a database-centric approach as it will generally have a lower RPO.

The following image shows where in the Azure portal you'd configure replication for Azure Site Recovery.

![Configuring Azure Site Recovery](https://learn.microsoft.com/en-us/training/wwl-data-ai/describe-high-availability-disaster-recovery-strategies/media/module-77-high-availability-final-07.png)

Why is this architecture worth considering?

* Azure Site Recovery works with more than just SQL Server.
* Azure Site Recovery may meet RTO and possibly RPO.
* Azure Site Recovery is provided as part of the Azure platform.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (7/9): Describe hybrid solutions

[Read in English](#)

# Describe hybrid solutions

You should now understand recovery time objectives (RTOs) and recovery point objectives (RPOs) as well as the different features both in SQL Server as well as Azure to increase availability, you can put all of that together and design a solution to meet your high availability and disaster recovery (HADR) requirements.

While an architecture can be deployed in one or more Azure regions, many organizations will need or want to have solutions that span both on premises and Azure, or possibly Azure to another public cloud. This type of architecture is known as a hybrid solution.

PaaS solutions by nature aren't designed to allow traditional hybrid solutions. HADR is provided by the Azure infrastructure. There are some exceptions. For example, SQL Serverâs transactional replication feature can be configured from a publisher located on premises (or another cloud) to an Azure SQL Managed Instance subscriber, but not the other way.

Hybrid solutions are therefore IaaS-based since they rely on traditional infrastructure. Hybrid solutions are useful. Not only can they be used to help migrate to Azure, but the most common usage of a hybrid architecture is to create a robust disaster recovery solution for an on premises system. For example, a secondary replica for an AG can be added in Azure. That means any associated infrastructure must exist, such as AD DS and DNS.

Arguably the most important consideration for a hybrid HADR solution that extends to Azure is networking. Not having the right bandwidth could mean missing your RTO and RPO. Azure has a fast networking option called ExpressRoute. If ExpressRoute isn't something your company can or will implement, configure a secure site-to-site VPN so that the Azure VMs act as an extension of your on-premises infrastructure. Exposing IaaS VMs directly to the public internet is discouraged.

Although not traditionally thought of as hybrid, Azure can also be used as the destination for a database backup and as cold, archival storage for backups.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (8/9): Module assessment

[Read in English](#)

# Module assessment

## Check your knowledge

1.

What is RPO?

The number of nodes in a cluster

The point to which data needs to be recovered after a failure

A partial database restores

2.

What is a hybrid solution?

A solution that has resources both in Azure and on premises or in another cloud provider

A solution that uses two different database engines, for example, MySQL and SQL Server

A solution that spans two different versions of SQL Server

3.

What is available after failover with database-level protection in SQL Server?

Logins, Databases, and SQL Server Agent Job

Databases and SQL Server Agent jobs

Whatever is in the databases; anything outside must be dealt with manually

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (1/2): Describe high availability and disaster recovery strategies

### Unit (9/9): Summary

[Read in English](#)

# Summary

Deploying the right HADR solution in Azure is more than just picking a feature. A solution must meet the requirements, and specifically, the RTO and RPO expected by the business. Depending on the path (IaaS or PaaS), there could be multiple options to choose from.

Now that you've reviewed this module, you should be able to:

* Explain recovery time objective (RTO)
* Explain recovery point objective (RPO)
* Explain the available HADR options for both IaaS and PaaS
* Devise a HADR strategy

---


## Module (2/2): Design a solution for backup and disaster recovery

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (1/10): Introduction

[Read in English](#)

# Introduction

Azure Architects design solutions to back up and recover their data to avoid costly business interruptions. Microsoft Azure provides an end-to-end backup and disaster recovery solution to support multiple scenarios. It's easy to implement, secure, scalable, and cost-effective.

### Meet Tailwind Traders

![](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-for-backup-disaster-recovery/media/tailwind-traders.png)

Tailwind Traders is a fictitious home improvement retailer. The company currently manages on-premises data centers to host their retail website. The data centers also store all the data and streaming video for the web applications.

The IT department performs all management tasks for the computing hardware and software. They handle the procurement process to buy new hardware, install and configure software, and deploy everything throughout the data center. These management responsibilities create some obstacles for delivering applications to Tailwind Traders' users and customers in a timely fashion. So, the company is shifting on-premises workloads to the cloud.

You're responsible for selecting appropriate backup solutions for migrated workloads. You also need to select an appropriate disaster recovery option for these workloads.

## Learning objectives

In this module, you learn how to:

* Design for backup and recovery.
* Design for Azure Backup.
* Design for Azure Blob Storage backup and recovery.
* Design for Azure Files backup and recovery.
* Design for Azure Virtual Machines backup and recovery.
* Design for Azure SQL backup and recovery
* Design for Azure Site Recovery.

## Skills measured

The content in the module helps you prepare for Exam AZ-305: Designing Microsoft Azure Infrastructure Solutions. The module covers the following course concept requirements:

Design business continuity solutions

* Recommend a recovery solution for Azure and hybrid workloads that meets recovery objectives.

## Prerequisites

* Conceptual knowledge of business continuity and disaster recovery solutions.
* Working experience with object replication, backup solution tools, and recovery options.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (2/10): Design for backup and recovery

[Read in English](#)

# Design for backup and recovery

Organizations, such as Tailwind Traders, require a high degree of reliability from their mission-critical apps. To achieve the desired reliability for on-premises based apps, it's typical to purchase more computing resource, such as servers and storage. Purchasing more computing resources builds redundancy into an on-premises infrastructure.

It's also vital that any mission-critical app, and its associated data, is recoverable following a failure. This recoverability is often provided by backup, restore components, and procedures. For organizations with apps hosted in Azure, or organizations with hybrid app deployments, there are other considerations and options.

Reliable apps are:

* Resilient to component failure.
* Highly available and can run in a healthy state with no significant downtime.

In this video, the instructor discusses the importance planning a backup and recovery strategy.

Note

This module uses the term resiliency as the ability of a system to gracefully handle and recover from failures, both inadvertent and malicious.

### Define your requirements

Defining your requirements involves:

* Identifying your business needs.
* Building your resiliency plan to address those needs.

Use the following table of considerations to provide guidance on this process.

| **Consideration** | **Description** |
| --- | --- |
| What are your workloads and their usage? | A workload is a distinct capability or task that is logically separated from other tasks, in terms of business logic and data storage requirements. Each workload probably has different requirements for availability, scalability, data consistency, and disaster recovery. |
| What are the usage patterns for your workloads? | Usage patterns can determine your requirements. Identify differences in requirements during both critical and noncritical periods. To ensure uptime, plan redundancy across several regions in case one region fails. Conversely, to minimize costs during noncritical periods, you can run your application in a single region. |
| What are the availability metrics? | Mean time to recovery (MTTR) and mean time between failures (MTBF) are the typically used metrics. MTBF is how long a component can reasonably expect to last between outages. MTTR is the average time it takes to restore a component after a failure. Use these metrics to determine where you need to add redundancy, and to determine service-level agreements (SLAs) for customers. |
| What are the recovery metrics? | The recovery time objective (RTO) is the maximum acceptable time one of your apps can be unavailable following an incident. The recovery point objective (RPO) is the maximum duration of data loss that is acceptable during a disaster. Also consider the recovery level objective (RLO). This metric determines the granularity of recovery. In other words, whether you must be able to recover a server farm, a web app, a site, or just a specific item. To determine these values, conduct a risk assessment. Ensure that you understand the cost and risk of downtime or data loss in your organization. |
| What are the workload availability targets? | To help ensure that your app architecture meets your business requirements, define target SLAs for each workload. Account for the cost and complexity of meeting availability requirements, in addition to application dependencies. |
| What are your SLAs? | In Azure, the SLA describes the Microsoft commitments for uptime and connectivity. If the SLA for a particular service is 99.9 percent, you should expect the service to be available 99.9 percent of the time. |

Tip

If the MTTR of any critical component in a highly available scenario exceeds the system RTO, then a failure in the system might cause an unacceptable business disruption. In other words, you can't restore the system within the defined RTO.

Define your own target SLAs for each workload in your solution by answering the preceding questions. This helps ensure that the architecture meets your business requirements. For example, if a workload requires 99.99 percent uptime, but depends on a service with a 99.9 percent SLA, that service can't be a single point of failure in the system.

After defining your recovery requirements, you can select a suitable recovery technology.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (3/10): Design for Azure Backup

[Read in English](#)

# Design for Azure Backup

Azure Backup uses Azure resources for short-term and long-term storage. Azure Backup minimizes or even eliminates the need for maintaining physical backup media. Some examples of backup media include tapes, hard drives, and DVDs.

![Diagram that shows the Azure Backup service with on-premises and cloud agents.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-for-backup-disaster-recovery/media/azure-backup-overview.png)

### Things to know about Azure Backup

Azure Backup offers multiple components that you can download and deploy on the appropriate computer, server, or in the cloud. The component (or agent) that you deploy depends on what you want to protect. The following table summarizes the types of backup you can perform with Azure Backup.

| Backup type | Description |
| --- | --- |
| **On-premises** | Back up files, folders, and system state with the Microsoft Azure Recovery Services (MARS) agent. You can also use System Center Data Protection Manager (DPM) or the Microsoft Azure Backup Server (MABS) agent to protect on-premises virtual machines (both Hyper-V and VMware) and other on-premises workloads. |
| **Azure Virtual Machines** | Back up entire Windows or Linux virtual machines (by using backup extensions), or back up files, folders, and system state with the MARS agent. |
| **Azure Files** | Back up Azure file shares to a storage account. |
| **SQL Server in Azure virtual machines** | Back up SQL Server databases running on Azure virtual machines. |
| **SAP HANA databases in Azure virtual machines** | Back up SAP HANA databases running on Azure virtual machines. |
| **Microsoft cloud** | Azure Backup can replace your existing on-premises or off-site backup solution with a cloud-based solution that's reliable, secure, and cost-competitive. |

#### Azure Backup storage vaults

Azure Backup organizes your backup data in a storage entity called a *vault*. A storage vault stores backup copies, recovery points, and backup policies. There are two types of vaults: Azure Backup and Azure Recovery Services. The primary differences are the types of supported data sources and Azure products.

* **Azure Backup vault**: Azure Backup vaults are used with Azure Backup only. Supported data sources include Azure Database for PostgreSQL servers, Azure blobs, and Azure disks.
* **Azure Recovery Services vault**: Azure Recovery Services vaults can be used with Azure Backup or Azure Site Recovery. Supported data sources include Azure virtual machines, SQL, or SAP HANA in an Azure virtual machine, and Azure file shares. You can back up data to a Recovery Services vault from Azure Backup Server, Azure Backup Agent, and System Center Data Protection Manager.

### Things to consider when using storage vaults

In your planning for Azure Backup and vault storage, consider the following points. Think about how you can use Azure Backup and storage vaults to support the Tailwind Traders BCDR requirements.

* **Consider vault organization**. Think about how you want to organize your storage vaults. If all your workloads are managed from a single subscription and single resource, you can use a single vault. If your workloads are spread across subscriptions, you can create multiple vaults. Use separate vaults for Azure Backup and Azure Site Recovery.
* **Consider Azure Policy**. For consistent policy settings across all your vaults, use Azure Policy to propagate your backup policy across multiple vaults. A backup policy is scoped to a vault.
* **Consider role-based protection**. Protect your vaults by using Azure role-based access control (RBAC). You can secure your vaults and manage access with role-based access.
* **Consider redundancy**. Specify how data in your vault is replicated for redundancy.

  + Use locally redundant storage (LRS) to protect against failure in a datacenter. LRS replicates data to a storage scale unit.
  + Use geo-redundant storage (GRS) to protect against region-wide outages. GRS replicates your data to a secondary region.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (4/10): Design for Azure blob backup and recovery

[Read in English](#)

# Design for Azure blob backup and recovery

Azure Backup provides [operational backup for Azure blobs](/en-us/azure/backup/blob-backup-overview), which is a local backup solution for Azure Blob Storage. In this backup method, your backup data is stored in your source Azure storage account rather than being transferred to an Azure Backup storage vault.

In this video, the instructor discusses blob soft delete and versioning.

### Things to know about Azure Blob Storage backup and recovery

Here are some of the prominent features available for backup and recovery of Azure Blob Storages.

* Operational backup for Azure blobs provides you with a *continuous backup* solution. You don't need to schedule any backups.
* All changes in an operational blob backup are retained for a specified period of time, and restorable from a selected point in time.
* The [soft delete feature](/en-us/azure/backup/backup-azure-security-feature-cloud) lets you protect your data from accidental deletion or corruption. During the retention period, you can restore a soft-deleted blob object to its state at the time it was deleted. Soft delete is available for blobs and containers.
* The retention period for deleted blobs or containers can be specified between 1 and 365 days. The default period is seven days.
* The operational backup solution supports [blob versioning](/en-us/azure/storage/blobs/versioning-enable). You can restore an earlier version of a blob, or recover your data after incorrect modification or deletion.
* The [point-in-time restore feature for block blobs](/en-us/azure/storage/blobs/point-in-time-restore-overview) lets you protect against accidental deletion or corruption. During the retention period, you can restore block blobs from the present state to a state at a previous time.
* The [resource lock](/en-us/azure/azure-resource-manager/management/lock-resources) feature prevents resources from being accidentally deleted or changed. You can set the resource lock to prohibit deletion or allow reading only.

Let's examine some of these features in more detail. As you review these options, consider which features can benefit the Tailwind Traders solution.

### Things to consider when using soft delete and versioning

You can implement the soft delete feature to protect an individual blob, snapshot, container, or blob version from accidental deletes or overwrites. Soft delete maintains the deleted data in the system for your specified retention period. During the retention period, you can restore a soft-deleted object to its state at the time it was deleted.

The following diagram shows a high-level view of the soft delete feature for containers and blobs, and blob versions.

![Diagram that shows a high-level view of the soft delete feature.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-for-backup-disaster-recovery/media/soft-delete.png)

There are different options for implementing soft delete and blob versioning:

* Implement [blob soft delete](/en-us/azure/storage/blobs/soft-delete-blob-enable) to restore a specific deleted file, such as a blob, snapshot, or blob version.
* Use [container soft delete](/en-us/azure/storage/blobs/soft-delete-container-enable) to restore a container and its contents.

  Note

  Container soft delete doesn't protect against the deletion of a storage account, but only against the deletion of containers in a storage account.
* Add [blob versioning](/en-us/azure/storage/blobs/versioning-enable) to automatically maintain previous versions of a blob. You can restore an earlier version of a blob, or use the feature to recover your data. Blob versioning is useful when you have multiple authors editing the same files. Implement blob versioning to maintain or restore individual changes from each author.

### Things to consider when using point-in-time restore

Like soft delete, [point-in-time restore for block blobs](/en-us/azure/storage/blobs/point-in-time-restore-overview) also protects against accidental deletion or corruption. Create a management policy for the source storage account and specify your retention period. During the retention period, you can restore block blobs from the present state to a state at a previous time. Point-in-time restore lets you test scenarios that require reverting a data set to a known state before you run further tests.

The following diagram shows how point-in-time restore works. One or more containers or blob ranges is restored to its previous state. The result of the process is to revert write and delete operations that occurred during the retention period.

![Diagram that shows how point-in-time restore works.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-for-backup-disaster-recovery/media/blob-point-restore.png)

### Things to consider when using resource locks

You can protect your data and avoid accidental changes by using [resource locks](/en-us/azure/azure-resource-manager/management/lock-resources). This feature prevents resources from being accidentally deleted or changed. There are two lock levels: CanNotDelete and ReadOnly.

* **CanNotDelete** permits authorized users to read and modify a resource, but they can't delete the resource without first removing the lock.
* **ReadOnly** allows authorized users to read a resource, but they can't delete or change the resource. Applying this lock is like restricting all authorized users to the permissions granted by the *Reader* role in Azure RBAC.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (5/10): Design for Azure files backup and recovery

[Read in English](#)

# Design for Azure files backup and recovery

Azure Files provides the capability to take [share snapshots of file shares](/en-us/azure/storage/files/storage-snapshots-files). Share snapshots give you an extra level of security, and help reduce the risk of data corruption or accidental deletion. You can also use share snapshots as a general backup for disaster recovery.

In this video, the instructor discusses Azure files backup and recovery.

### Things to know about Azure File share backup and recovery

Let's review some of the characteristics regarding backup and recovery of Azure file shares.

* Share snapshots capture the share state at that specific point in time.
* Snapshots can be created manually by using the Azure portal, REST API, client libraries, the Azure CLI, and PowerShell.
* Snapshots can be automated by using Azure Backup and backup policies.
* Snapshots are at the root level of a file share and apply to all the folders and files contained in the share. Retrieval is provided at the individual file level.
* Snapshots are incremental. Only the deltas between your snapshots are stored.
* After a share snapshot is created, it can be read, copied, or deleted, but it can't be modified.
* You can't delete a share that has share snapshots. To delete the share, you must delete all the share snapshots.

Important

Snapshots aren't a replacement for cloud-side backups.

#### Automated file share backups

You can automate and manage your Azure file shares snapshots. Automating snapshot backups with Azure Backup is the recommended approach. The following diagram shows how automatic backups of file shares can be restored from a Recovery Services vault.

![Diagram that shows how Azure file shares snapshots are restored from a Recovery Services vault in Azure Backup.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-for-backup-disaster-recovery/media/file-share-automated.png)

* Azure Backup keeps the metadata about the snapshot backup in the Recovery Services vault, but no data is transferred. This method provides you with a fast backup solution that has built-in backup and reporting.
* When Azure Backup is enabled on the file share, the soft delete feature is also enabled.
* You can configure snapshot backups for daily, weekly, monthly, or yearly retention.

### Things to consider when using file share backups

Take a moment to review some considerations for creating and recovering from file share backups. Think about how you can use this approach to support the Tailwind Traders BCDR requirements.

* **Consider instant restore.** Azure file share backup uses file share snapshots. You can select just the files you want to restore instantly.
* **Consider alerts and reporting**. You can configure alerts for backup and restore failures and use the reporting solution provided by Azure Backup. These reports provide insights on file share backups.
* **Consider self-service restore**. Azure Backup uses server endpoint Windows Volume Shadow Copy Service (VSS) snapshots. You might consider giving advanced users the ability to restore files themselves.
* **Consider on-demand backups**. Azure Backup policies are limited to scheduling a backup once a day. If a user creates a file in the morning and works on it all day, a nightly backup doesn't include the new file. For these reasons, consider on-demand backups for the most critical file shares.
* **Consider file share organization**. Organize your file shares according to how you intend to store the data in backups. You might separate your file shares for backup according to public facing data versus internal file shares.
* **Consider code deployments**. If a bug or application error is introduced with the new deployment, you can go back to a previous version of your data on that file share. To help protect against these scenarios, you can take a share snapshot before you deploy new application code.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (6/10): Design for Azure virtual machine backup and recovery

[Read in English](#)

# Design for Azure virtual machine backup and recovery

Azure Backup provides independent and isolated [backups for Azure virtual machines](/en-us/azure/backup/backup-azure-vms-introduction). You can use Azure Backup to take snapshot backups and restore the data on your virtual machines if there's data corruption or accidental deletion.

In this video, the instructor discusses considerations for virtual machine backup and recovery.

### Things to know about virtual machine backup and recovery

Let's examine how Azure Backup supports backup and recovery of Azure virtual machines.

* Azure Backup allows for simple configuration and scaling for Windows and Linux virtual machines.

  Note

  Azure Backup has specialized offerings for database workloads like SQL Server and SAP HANA. These offerings are workload-aware, provide 15-minute RPO (recovery point objective), and allow back up and restore of individual databases.
* The backup job for a virtual machine involves two phases:

  + First, a virtual machine snapshot is taken.
  + Second, the virtual machine snapshot is transferred to a Recovery Services vault.

  The transfer of the backup data to the Recovery Services vault has no effect on your production workloads.
* Azure virtual machine backups stored in a Recovery Services vault provide built-in management of recovery points.
* Virtual machine backups are optimized so you can easily restore a full backup, or from a specific recovery point.
* Snapshot backups support [different levels of consistency](/en-us/azure/backup/backup-azure-vms-introduction#snapshot-consistency), including *Application*, *System*, and *Crash*.
* Virtual machine backups are encrypted at rest with Storage Service Encryption (SSE). Azure Backup can also back up Azure virtual machines that are encrypted by using Azure Disk Encryption.

The following image shows a high-level view of how Azure virtual machines are backed up with Azure Backup.

![Diagram that shows how Azure virtual machine snapshot backups are stored in a Recovery Services vault.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-for-backup-disaster-recovery/media/virtual-machine-backups.png)

### Things to consider when using virtual machine backup and recovery

Here are some things to review when planning backup and recovery for your virtual machines. Consider how you can use Azure virtual machine backups in the Tailwind Traders BCDR solution.

* **Consider your backup schedule**. Identify the best backup schedule for your business needs. To distribute backup traffic, consider backing up different virtual machines at different times of the day, and make sure the backup times don't overlap. Ensure your backup scheduled start time is during nonpeak production application times.
* **Consider backup frequency**. Determine how frequently you need to create fresh backups. Implement both short-term (daily) and long-term (weekly) backups. If you need to take a backup outside of your scheduled via backup policy, you can use an on-demand backup. You might do on-demand backups multiple times per day when scheduled backup permits only one backup per day.
* **Consider backup policies**. Create a single backup policy for a group of virtual machines that require the same schedule start time, frequency, and retention settings. You might establish a backup policy for critical virtual machines, and a separate policy for noncritical machines.
* **Consider plan changes**. After you implement your backup solution, continue to monitor and review your plan. As your business requirements change, make sure to review and change your backup policies. Enable monitoring and alerting features and review the results.
* **Consider practice restore runs**. Restoring backups for virtual machines can be time-consuming. It's a recommended practice to try restoring from your backups before you experience a critical scenario where recovery is essential.

  The total restore time depends on the Input/Output operations per second (IOPS) and the throughput of the storage account. The total restore time can be affected if the target storage account is loaded with other application read and write operations. To improve restore operation, select a storage account that isn't loaded with other application data.
* **Consider throttling during restore**. If you're restoring virtual machines from a single Recovery Services vault, we highly recommend that you use different general-purpose v2 storage accounts. By using a v2 storage account, you can ensure your target storage account doesn't get throttled. Consider a scenario where each virtual machine must have a different storage account. If 10 virtual machines are being restored, plan to use 10 different storage accounts.
* **Consider Cross Region Restore (CRR)**. CRR allows you to restore Azure virtual machines in a secondary region, which is an Azure paired region. This option lets you conduct drills to meet audit or compliance requirements. You can also restore the virtual machine or its disk if there's a disaster in the primary region. CRR is an opt-in feature for any Recovery Services vault. CRR also works for SQL databases and SAP HANA databases hosted on Azure virtual machines.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (7/10): Design for Azure SQL backup and recovery

[Read in English](#)

# Design for Azure SQL backup and recovery

It's essential that you can recover your SQL database data. You should consider automated backups of your Azure SQL Database and Azure SQL Managed Instances. Database backups enable database restoration to a specified point in time and within a configured retention period.

### Describe automated backups

Both SQL Database and SQL Managed Instance use SQL Server technology to create [full backups](/en-us/sql/relational-databases/backup-restore/full-database-backups-sql-server) every week, [differential backups](/en-us/sql/relational-databases/backup-restore/differential-backups-sql-server) every 12-24 hours, and [transaction log backups](/en-us/sql/relational-databases/backup-restore/transaction-log-backups-sql-server) every 5 to 10 minutes. The frequency of transaction log backups is based on the compute size and the amount of database activity. When you restore a database, the service determines which full, differential, and transaction log backups need to be restored.

* **Full backups**: In a full backup, everything in the database and the transaction logs is backed up. SQL Database makes a full backup once a week.
* **Differential backups**: In a differential backup, everything that changed since the last full backup is backed up. SQL Database makes a differential backup every 12 - 24 hours.
* **Transactional backups**: In a transactional backup, the contents of the transaction logs are backed up. If the latest transaction log fails or is corrupted, the option is to fall back to the previous transaction log backup. Transactional backups enable administrators to restore up to a specific time, which includes the moment before data was mistakenly deleted. Transaction log backups every five to 10 minutes.

### Describe backup usage cases

You can use the automated backups in several ways.

* [Restore an existing database to a point in time in the past](/en-us/azure/azure-sql/database/recovery-using-backups) within the retention period. This operation creates a new database on the same server as the original database but uses a different name to avoid overwriting the original database. After the restore completes, you can delete the original database.
* [Restore a deleted database to the time of deletion](/en-us/azure/azure-sql/database/recovery-using-backups) or to any point in time within the retention period. The deleted database can be restored only on the same server or managed instance where the original database was created.
* [Restore a database to another geographic region](/en-us/azure/azure-sql/database/recovery-using-backups). Geo-restore allows you to recover from a geographic disaster when you can't access your database or backups in the primary region. It creates a new database on any existing server or managed instance, in any Azure region.
* [Restore a database from a specific long-term backup](/en-us/azure/azure-sql/database/long-term-retention-overview) of a single database or pooled database. If the database is configured with a long-term retention policy, you can restore an old version of the database.

### Long-term backup retention policies

Azure SQL Database automatic backups remain available to restore for up to 35 days. This period is enough for the purposes of day-to-day administration. But sometimes you might need to retain data for longer periods. For example, data protection regulations in your local jurisdiction might require you to keep backups for several years.

For these requirements, use the long-term retention (LTR) feature. This way, you can store Azure SQL Database backups in read-access geo-redundant storage (RA-GRS) blobs for up to 10 years. If you need access to any backup in LTR, you can restore it as a new database by using either the Azure portal or PowerShell.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (8/10): Design for Azure Site Recovery

[Read in English](#)

# Design for Azure Site Recovery

[Azure Site Recovery](/en-us/azure/site-recovery/site-recovery-overview) provides BCDR features for your applications in Azure, on-premises, and in other cloud providers. The service offers plans to help automate your disaster recovery. You can define how your virtual machines are failed over, and the order in which they're restarted after successful failover.

### Things to consider when using Site Recovery

Azure Site Recovery provides a simple BCDR solution with management support from the Azure portal. Set up and manage replication, fail over, and failback for your virtual machines from a single location.

Let's review some of the many capabilities of Azure Site Recovery.

| Feature | Description |
| --- | --- |
| **Replicate Azure virtual machines** | Set up disaster recovery of your Azure virtual machines, and fail over from a primary region to a secondary region. |
| **Replicate on-premises virtual machines** | Replicate your on-premises virtual machines and physical servers to Azure, or to a secondary on-premises datacenter. |
| **Replicate workloads** | Replicate any workload running on supported Azure virtual machines, on-premises Hyper-V and VMware virtual machines, and Windows or Linux physical servers. |
| **Automate BCDR tasks** | Automate your BCDR tasks and further reduce your recovery time objective. You can use Azure Site Recovery to set up automatic periodic test failovers, and monitor the overall effectiveness of the recovery process. |
| **Maintain data resilience** | Orchestrate replication without intercepting app data by using Azure Site Recovery. When failover occurs, Azure virtual machines are created based on the replicated data. When you replicate to Azure, data is stored in Azure Storage, and you gain the resilience provided by that service. |
| **Meet RTO and RPO targets** | Keep the RTO and RPO goals within the defined organizational limits. Azure Site Recovery provides continuous replication for Azure virtual machines and VMware virtual machines, and replication frequency as low as 30 seconds for Hyper-V. |
| **Maintain consistent apps after failover** | By using app-consistent snapshots, you can replicate from specific recovery points. These snapshots capture disk data, data in memory, and all in process transactions. |
| **Test without disruption** | Run disaster recovery tests without affecting ongoing replication. |
| **Run flexible failovers** | Execute planned failovers for expected outages with no data loss. Run unplanned failovers with minimal data loss, and fail back to your primary site when it's available again. |
| **Customize recovery plans** | Create recovery plans so you can customize and sequence the failover and recovery of your multi-tier apps running on multiple virtual machines. Group virtual machines together in a recovery plan, and add scripts and manual actions as needed. Integrate recovery plans with Azure Automation runbooks. |
| **Integrate with BCDR technologies** | Integrate Azure Site Recovery with other BCDR technologies. Use Site Recovery to protect the SQL Server backend of your corporate workloads. Because of its native support for SQL Server AlwaysOn, you can manage the failover of availability groups. |
| **Access Azure Automation integration** | Download from the Azure Automation library and integrate app-specific scripts with Azure Site Recovery. |

## Use Azure Site Recovery with Azure Backup

Let's examine how you can implement Azure Site Recovery with Azure Backup for a BCDR solution.

Suppose you have an on-premises environment with a Hyper-V host server for hosting virtual machines. You want to back up all the files and folders in your virtual machine to Azure. You also want to protect any workloads running on your virtual machine and keep them running if the virtual machine fails. Azure Backup and Site Recovery can be used together in a single solution.

![Diagram that shows a BCDR solution with Azure Site Recovery and Azure Backup.](https://learn.microsoft.com/en-us/training/wwl-azure/design-solution-for-backup-disaster-recovery/media/site-recovery.png)

In this scenario, Azure Backup periodically backs up the files and folders on your Windows machine to Azure. This process ensures the data is secure and retrievable even if the whole on-premises environment stops functioning. Separately, Azure Site Recovery is used to protect your running workloads and keep them running. Because Site Recovery can replicate frequently, the RTO for your workloads can be reduced.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (9/10): Module assessment

[Read in English](#)

# Module assessment

Tailwind Traders is assessing their backup continuity and disaster recovery plan. You're responsible for selecting an appropriate backup solution for migrated workloads. As part of your plan, you also need to select an appropriate disaster recovery option for these workloads. Here are some specific requirements.

* **Regional outage option for Azure virtual machine backups.** The company has stringent recovery time objectives and recovery point objectives. The IT department is concerned about regional outages and requests a solution.
* **Backup option for on-premises virtual machines.** The IT department needs a way to back up on-premises virtual machines. They want to define the frequency and only pay-as-they-go for storage.
* **Database backup option for Azure SQL databases.** The company has several Azure SQL databases in an elastic pool. The IT department needs a solution for when the primary database fails or needs to be offline.
* **Accidental deletion and recovery of video files.** Each product in the retail catalog has an associated video. This video is critical to the marketing of the product on the company website. The IT department wants to ensure they can recover snapshots of these files, if they're deleted.

### Answer the following questions

Choose the best response for each question.

1.

What replication option would be best for the Azure virtual machine backups?

Azure Site Recovery

Azure Backup

Active geo-replication

2.

What backup solution is best for the on-premises virtual machines?

Azure Site Recovery

Azure Backup

Active geo-replication

3.

What solution would be best for the Azure SQL database requirement?

Azure Site Recovery

Azure Backup

Active geo-replication.

4.

To address the companyâs concern with accidental data deletion, which of these solutions is best?

Enable disk caching

Enable soft delete

Add a resource lock to the storage account

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/2): Design a solution for backup and disaster recovery

### Unit (10/10): Summary and resources

[Read in English](#)

# Summary and resources

Azure Architects understand how to design solutions to back up their data and support disaster recovery. These solutions help to avoid costly business interruptions due to component failures, malicious attacks, and outages. Microsoft Azure provides an end-to-end backup and disaster recovery solution that's secure, scalable, and resilient, while remaining cost-effective.

In this module, you learned how to select appropriate backup solutions for Azure workloads. You also reviewed how to select appropriate disaster recovery options for these workloads. You explored backup and recovery options for Azure files, blobs, virtual machines, and SQL databases. You examined how to design solutions for several Azure services, including Azure Backup and Azure Site Recovery.

## Learn more with Copilot

Copilot can assist you in designing Azure infrastructure solutions. Copilot can compare, recommend, explain, and research products and services where you need more information. Open a Microsoft Edge browser and choose Copilot (top right) or navigate to copilot.microsoft.com. Take a few minutes to try these prompts and extend your learning with Copilot.

* What Azure backup and recovery services are available for virtual machine workloads? What should I consider when deciding among the choices?
* What backup options are available for Azure SQL database? Provide when to use each option.

## Learn more with documentation

* Read more about [Azure file share backup](/en-us/azure/backup/azure-file-share-backup-overview).
* Peruse [Azure Backup service documentation](/en-us/azure/backup).
* Explore [Azure Recovery Services vaults](/en-us/azure/backup/backup-azure-recovery-services-vault-overview).
* Peruse [Azure Site Recovery documentation](/en-us/azure/site-recovery/).
* Examine [Azure to Azure disaster recovery architecture](/en-us/azure/site-recovery/azure-to-azure-architecture).
* Use [auto-failover groups to enable transparent and coordinated failover of multiple databases](/en-us/azure/azure-sql/database/auto-failover-group-overview).
* Explore [Azure Storage redundancy](/en-us/azure/storage/common/storage-redundancy).
* Back up [Azure file shares](/en-us/azure/backup/backup-afs).

## Learn more with self-paced training

* Discover [disaster recovery and backup](/en-us/training/modules/cmu-disaster-recovery-backup/).
* Explore [Microsoft Azure Well-Architected Framework - Reliability](/en-us/training/modules/azure-well-architected-reliability/).
* Describe [high-availability and disaster-recovery strategies](/en-us/training/modules/describe-high-availability-disaster-recovery-strategies/).

## Learn more with optional practical exercises

* Protect your [virtual machines by using Azure Backup](/en-us/training/modules/protect-virtual-machines-with-azure-backup/). *Azure subscription required*.

---

