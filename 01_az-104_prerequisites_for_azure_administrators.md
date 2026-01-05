# Learning Path: AZ-104: Prerequisites for Azure administrators

Source: https://learn.microsoft.com/en-us/training/paths/az-104-administrator-prerequisites/

## Table of Contents

- [Module (1/3): Introduction to Azure Cloud Shell](#module-13-introduction-to-azure-cloud-shell)
  - [Unit (1/6): Introduction](#unit-16-introduction)
  - [Unit (2/6): What is Azure Cloud Shell?](#unit-26-what-is-azure-cloud-shell)
  - [Unit (3/6): How does Azure Cloud Shell work?](#unit-36-how-does-azure-cloud-shell-work)
  - [Unit (4/6): When should you use Azure Cloud Shell?](#unit-46-when-should-you-use-azure-cloud-shell)
  - [Unit (5/6): Module assessment](#unit-56-module-assessment)
  - [Unit (6/6): Summary](#unit-66-summary)
- [Module (2/3): Introduction to PowerShell](#module-23-introduction-to-powershell)
  - [Unit (1/7): Introduction](#unit-17-introduction)
  - [Unit (2/7): What is PowerShell?](#unit-27-what-is-powershell)
  - [Unit (3/7): Exercise - Run your first PowerShell commands](#unit-37-exercise---run-your-first-powershell-commands)
  - [Unit (4/7): Locate commands](#unit-47-locate-commands)
  - [Unit (5/7): Exercise - Locate commands](#unit-57-exercise---locate-commands)
  - [Unit (6/7): Module assessment](#unit-67-module-assessment)
  - [Unit (7/7): Summary](#unit-77-summary)
- [Module (3/3): Deploy Azure infrastructure by using JSON ARM templates](#module-33-deploy-azure-infrastructure-by-using-json-arm-templates)
  - [Unit (1/7): Introduction](#unit-17-introduction)
  - [Unit (2/7): Explore Azure Resource Manager template structure](#unit-27-explore-azure-resource-manager-template-structure)
  - [Unit (3/7): Exercise - Create and deploy an Azure Resource Manager template](#unit-37-exercise---create-and-deploy-an-azure-resource-manager-template)
  - [Unit (4/7): Add flexibility to your Azure Resource Manager template by using parameters and outputs](#unit-47-add-flexibility-to-your-azure-resource-manager-template-by-using-parameters-and-outputs)
  - [Unit (5/7): Exercise - Add parameters and outputs to your Azure Resource Manager template](#unit-57-exercise---add-parameters-and-outputs-to-your-azure-resource-manager-template)
  - [Unit (6/7): Module assessment](#unit-67-module-assessment)
  - [Unit (7/7): Summary](#unit-77-summary)

---


## Module (1/3): Introduction to Azure Cloud Shell

> **Context**: Module (1/3): Introduction to Azure Cloud Shell

### Unit (1/6): Introduction

[Read in English](#)

# Introduction

Azure Cloud Shell is a browser-accessible command-line experience for managing Azure resources. It provides the flexibility of choosing the shell experience that best suits the way you work, either Bash or PowerShell. Traditionally, to interact with Azure resources via command-line, you need to install the necessary components into your local computer (PC, Mac, Linux). With Cloud Shell, you have an authenticated, interactive shell that isn't part of a local machine.

You're an IT admin for Contoso Corporation, responsible for the cloud infrastructure on which the company hosts its applications. These applications use different cloud resources, such as Azure VMs, Azure blob storage, Azure networking, and others. On many occasions, you're asked to perform operations on these cloud resources at moments when youâre not using your work laptop. In some cases, you have a friendâs laptop, a smartphone, or another personal PC.

This module explains what Azure Cloud Shell does, how it works, and when you should choose to use Cloud Shell as a solution to meet your organization's needs.

## Learning objectives

In this module, you'll:

* Describe Azure Cloud Shell and the functionality it provides.
* Determine whether Cloud Shell meets the needs of your organization.
* Recognize how to use Cloud Shell and persist files for multiple sessions.

---

> **Context**: Module (1/3): Introduction to Azure Cloud Shell

### Unit (2/6): What is Azure Cloud Shell?

[Read in English](#)

# What is Azure Cloud Shell?

Azure Cloud Shell is a command-line environment you can access through your web browser. You can use this environment to manage Azure resources, including VMs, storage, and networking. Just like you do when using the Azure CLI or Azure PowerShell.

Because Microsoft manages Cloud Shell, you always have access to the most recent versions of the Azure CLI and PowerShell modules right from any browser. You don't have to worry about keeping modules up to date. With Cloud Shell, you just open your browser and sign in. Just like that, you have access to a command-line environment fully connected with your account's permissions and the resources to which you have access. All that works in an infrastructure that's compliant with double encryption at rest by default. You don't need to take any further action!

Azure Cloud Shell also provides cloud storage to persist files such as SSH keys, scripts, and more. This functionality lets you access important files in between sessions and with different machines. Finally, you can use the Cloud Shell editor to make changes to files, such as scripts, that are saved into this cloud storage directly from the Cloud Shell interface.

---

> **Context**: Module (1/3): Introduction to Azure Cloud Shell

### Unit (3/6): How does Azure Cloud Shell work?

[Read in English](#)

# How does Azure Cloud Shell work?

As an IT admin for Contoso Corporation, you're frequently on-call to perform administrative tasks and resolve workload disruptions to resources in your organization's Azure subscriptions. When visiting a family member during a weekend that you're on call, the development team notifies you of a problem with an Azure virtual machine (VM). The VM became nonresponsive during scheduled maintenance for the upgrade of an application that runs on it. Because the developers weren't granted access to the underlying Azure virtual machine hosting infrastructure, they're only able to remotely access the VM when it's operating normally. So, you're being called to diagnose and remediate the problem.

Since you're visiting family, you donât have access to your administrative workstation and diagnostic scripts. You do have access to a laptop with an internet browser. Using the laptop, you browse to the Azure portal, authenticate against your organizationâs Azure subscription, open Azure Cloud Shell, mount an Azure File Share, access your diagnostic scripts, and diagnose and remediate the problems with the VM, returning it to operation.

## Access Cloud Shell

You have a few different options for accessing Azure Cloud Shell:

* From a direct link: <https://shell.azure.com>

  [![A screenshot of Cloud Shell accessed directly from a link.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/access-cloud-shell-directly.png)](media/access-cloud-shell-directly.png#lightbox)
* From the Azure portal

  [![A screenshot of Cloud Shell accessed from Azure portal.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/access-cloud-shell-from-azure-portal.png)](media/access-cloud-shell-from-azure-portal.png#lightbox)
* From code snippets when accessing Microsoft Learn:

  [![A screenshot of Cloud Shell accessed from code snippets.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/access-cloud-shell-from-code-snippets.png)](media/access-cloud-shell-from-code-snippets.png#lightbox)

When you open a Cloud Shell session, a temporary host is allocated to your session. This VM is preconfigured with the latest versions of PowerShell and Bash. You can then select the command-line experience you want to use:

[![A screenshot of how to choose a command-line experience in a Cloud Shell session.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/select-cli-experience.png)](media/select-cli-experience.png#lightbox)

After you select the shell experience you want to use, you can start managing your Azure resources:

[![A screenshot of how to use Cloud Shell to manage Azure resources.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/manage-azure-resources-in-cloud-shell.png)](media/manage-azure-resources-in-cloud-shell.png#lightbox)

Cloud Shell sessions terminate after 20 minutes of inactivity. When a session terminates, files on your CloudDrive are persisted, but you need to start a new session to access the Cloud Shell environment.

## Access your own scripts and files

When using Cloud Shell, you might also need to run scripts or use files for different actions. You can persist files on Cloud Shell by using the Azure CloudDrive:

[![A screenshot of how to access CloudDrive in a Cloud Shell session.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/use-azure-cloud-drive.png)](media/use-azure-cloud-drive.png#lightbox)

After uploading files, you can interact with them as you would in a regular PowerShell or Bash session:

[![A screenshot of how to manage files in CloudDrive.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/manage-files-in-cloud-drive.png)](media/manage-files-in-cloud-drive.png#lightbox)

Now that your file resides on CloudDrive, you can close the session and open another session on a different device and still access the same file. Cloud Shell also lets you map an Azure Storage File Share, which is tied to a specific region. Access to an Azure File Share lets you work with the contents of that share through Cloud Shell.

If you need to edit scripts hosted on the CloudDrive or File Share, you can use the Cloud Shell editor. Select the curly brackets {} icon on the browser and open the file you want to edit, or use the command `code` and specify the filename; for example:

```
code temp.txt
```

[![A screenshot of how to access the Cloud Shell editor mode.](https://learn.microsoft.com/en-us/training/modules/intro-to-azure-cloud-shell/media/cloud-shell-edit-scripts.png)](media/cloud-shell-edit-scripts.png#lightbox)

Note

The `code` command only works in the Classic mode in Cloud Shell. To enable Classic mode, select the **More** icon (**...**), then select **Settings** > **Go to Classic version**.

## Cloud Shell tools

If you need to manage resources (such as Docker containers or Kubernetes Clusters) or want to use non-Microsoft tools (such as Ansible and Terraform) in Cloud Shell, the Cloud Shell session comes with these add-ons already preconfigured.

Hereâs a list of all add-ons available to you within a Cloud Shell session:

| Category | Name |
| --- | --- |
| **Linux tools** | bash zsh sh tmux dig |
| **Azure tools** | [Azure CLI](/en-us/cli/azure/) AzCopy Azure Functions CLI Service Fabric CLI Batch Shipyard blobxfer |
| **Text editors** | code (Cloud Shell editor) vim nano emacs |
| **Source control** | git |
| **Build tools** | make maven npm pip |
| **Containers** | Docker Machine Kubectl Helm DC/OS CLI |
| **Databases** | MySQL client PostgreSql client sqlcmd Utility mssql-scripter |
| **Other** | iPython Client Cloud Foundry CLI Terraform Ansible Chef InSpec Puppet Bolt HashiCorp Packer Office 365 CLI |

---

> **Context**: Module (1/3): Introduction to Azure Cloud Shell

### Unit (4/6): When should you use Azure Cloud Shell?

[Read in English](#)

# When should you use Azure Cloud Shell?

As an IT Admin for Contoso Corporation, you need alternatives to interact with Azure resources from the command line even when not using your default administrative device.

You can use Azure Cloud Shell to:

* Open a secure command-line session from any browser-based device.
* Interact with Azure resources without the need to install plug-ins or add-ons to your device.
* Persist files between sessions for later use.
* Use either Bash or PowerShell, whichever you prefer, to manage Azure resources.
* Edit files (such as scripts) via the Cloud Shell editor.

You shouldn't use Azure Cloud Shell if:

* You intend to leave a session open for more than 20 minutes for long running scripts or activities. In these cases, your session is disconnected without warning, and the current state is lost.
* You need admin permissions, such as sudo access, from within the Azure CLI or PowerShell environment.
* You need to install tools that aren't supported in the limited Cloud Shell environment, but instead require an environment such as a custom virtual machine or container.
* You need storage from different regions. You might need to back up and synchronize this content since only one region can have the storage allocated to Azure Cloud Shell.
* You need to open multiple sessions at the same time. Azure Cloud Shell allows only one instance at time and isn't suitable for concurrent work across multiple subscriptions or tenants.

---

> **Context**: Module (1/3): Introduction to Azure Cloud Shell

### Unit (5/6): Module assessment

[Read in English](#)

# Module assessment

## Check your knowledge

1.

Which of these methods can you use to access Azure Cloud Shell from a computer running Windows 11?

Install Windows Subsystem for Linux and make an SSH connection to Azure.

Make a Remote Desktop Protocol connection to Azure.

Use the Microsoft Edge Browser to log into an Azure Subscription.

2.

You want to store a script that you constantly use for operations on Azure resources. This script needs to be rapidly available when you open a new Azure Cloud Shell session. Which of these procedures should you use?

Upload the script to your CloudDrive on an Azure Cloud Shell session.

Create a new script and store it on an Azure Storage Blob.

Use Cloud Shell editor to create and edit the script you want to use.

3.

You have a script stored on the Cloud Shell storage. You constantly use this script for resource management, but you need to perform small changes to it. Which of these solutions is the best way to handle the situation?

Download the script from the Azure Cloud Shell session, edit the script, and upload it back before using it.

Push the script to GitHub and run it from the Azure Cloud Shell session.

Use the Cloud Shell editor to make the necessary changes and save it directly on the CloudDrive.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (1/3): Introduction to Azure Cloud Shell

### Unit (6/6): Summary

[Read in English](#)

# Summary

Azure Cloud Shell is a browser-accessible command-line experience for managing Azure resources. Rather than having to configure an Azure CLI or PowerShell session from your workstation, you can access Cloud Shell on any standard, compliant browser.

Cloud Shell provides the flexibility of choosing the shell experience that best suits the way you work, allowing you to work either in Bash or PowerShell, right from the browser. Cloud Shell also provides you with the mechanisms to persist files between sessions, and provides access to a minimalist version of the Visual Studio Code editor for more complex operations.

## Learn more

Check out these articles to learn more about Azure Cloud Shell.

[Azure Cloud Shell Overview](/en-us/azure/cloud-shell/overview)

[Azure Cloud Shell â Browser-Based Command Line](https://azure.microsoft.com/features/cloud-shell/)

---


## Module (2/3): Introduction to PowerShell

> **Context**: Module (2/3): Introduction to PowerShell

### Unit (1/7): Introduction

[Read in English](#)

# Introduction

PowerShell is a command-line shell and a scripting language all in one. It was designed as a task engine that uses cmdlets to wrap tasks that people need to do. In PowerShell, you can run commands on local or remote machines. You can do tasks like managing users and automating workflows.

Whether you're part of an operations team or a development team that's adopting DevOps principles, PowerShell can help. You can use it to address various tasks, such as managing cloud resources and continuous integration and continuous delivery (CI/CD). PowerShell offers many helpful commands, but you can expand its capabilities at any time by installing modules.

When you install PowerShell, you can evaluate its features to see if it's a good fit for your team.

## Learning objectives

After completing this module, you'll be able to:

* Understand what PowerShell is and what you can use it for.
* Use PowerShell commands to automate tasks.

## Prerequisites

* Basic familiarity with using a command-line shell like Command Prompt or Git Bash.
* Visual Studio Code installed.
* Ability to install Visual Studio Code extensions.
* Ability to install software on your computer, if you're not using a Windows operating system.

---

> **Context**: Module (2/3): Introduction to PowerShell

### Unit (2/7): What is PowerShell?

[Read in English](#)

# What is PowerShell?

PowerShell consists of two parts: a command-line shell and a scripting language. It started out as a framework to automate administrative tasks in Windows. PowerShell has grown into a cross-platform tool that's used for many kinds of tasks.

A command-line shell lacks a graphical interface, where you use a mouse to interact with graphical elements. Instead, you type text commands into a computer console. Here are some of the benefits of using a console:

* Interacting with a console is often faster than using a graphical interface.
* In a console, you can run batches of commands, so it's ideal for task automation for continuous-integration pipelines.
* You can use a console to interact with cloud resources and other resources.
* You can store commands and scripts in a text file and use a source-control system. This capability is probably one of the biggest benefits, because your commands are repeatable and auditable. In many systems, especially government systems, everything must be traced and evaluated, or *audited*. Audits cover everything from database changes to changes done by a script.

## Features

PowerShell shares some features with traditional shells:

* **Built-in help system**: Most shells have some kind of help system, in which you can learn more about a command. For example, you can learn what the command does and what parameters it supports. The help system in PowerShell provides information about commands and also integrates with online help articles.
* **Pipeline**: Traditional shells use a pipeline to run many commands sequentially. The output of one command is the input for the next command. PowerShell implements this concept like traditional shells, but it differs because it operates on objects over text. You learn more about this feature later in this module.
* **Aliases**: Aliases are alternate names that can be used to run commands. PowerShell supports the use of common aliases such as `cls` (clear the screen) and `ls` (list the files). Therefore, new users can use their knowledge of other frameworks and don't necessarily have to remember the PowerShell name for familiar commands.

PowerShell differs from a traditional command-line shell in a few ways:

* **It operates on objects over text.** In a command-line shell, you have to run scripts whose output and input might differ, so you end up spending time formatting the output and extracting the data you need. By contrast, in PowerShell you use objects as input and output. That means you spend less time formatting and extracting.
* **It has cmdlets.** Commands in PowerShell are called cmdlets (pronounced *commandlets*). In PowerShell, cmdlets are built on a common runtime rather than separate executables as they are in many other shell environments. This characteristic provides a consistent experience in parameter parsing and pipeline behavior. Cmdlets typically take object input and return objects. The core cmdlets in PowerShell are built in .NET Core, and are open source. You can extend PowerShell by using more cmdlets, scripts, and functions from the community and other sources, or you can build your own cmdlets in .NET Core or PowerShell.
* **It has many types of commands.** Commands in PowerShell can be native executables, cmdlets, functions, scripts, or aliases. Every command you run belongs to one of these types. The words *command* and *cmdlet* are often used interchangeably, because a cmdlet is a type of command.

## Installation

In this module, you practice using PowerShell on your computer. PowerShell is available across platforms. However, if you use a computer that runs Linux, macOS, or an older version of Windows, you need to install it.

Instructions for installing PowerShell are different for each OS. Before you continue, take a few minutes to install PowerShell or to verify your PowerShell installation. The next unit in this module shows you how to verify your installation.

### Windows

If you're running Windows 8 or later, a version of PowerShell called *Windows PowerShell* should already be installed. This version differs slightly from the most up-to-date PowerShell release, but it works fine for learning purposes.

You can open Windows PowerShell from the Start menu.

### Other operating systems

If your computer runs something other than Windows 8 or later, you need to install PowerShell. To find the installation instructions for your OS, see [Install various versions of PowerShell](/en-us/powershell/scripting/install/installing-powershell?azure-portal=true).

### PowerShell extension for Visual Studio Code

We recommend that you use the [PowerShell extension for Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=ms-vscode.PowerShell&azure-portal=true) to author your PowerShell scripts and to run the commands in this module. This extension lets you run commands, and also helps you with snippets, code completion, and syntax highlighting.

---

> **Context**: Module (2/3): Introduction to PowerShell

### Unit (3/7): Exercise - Run your first PowerShell commands

[Read in English](#)

# Exercise - Run your first PowerShell commands

Note

In this unit, you use Azure Cloud Shell as a terminal. You can access Cloud Shell through the [Azure portal](https://portal.azure.com/) or the [Cloud Shell sign-in](https://shell.azure.com). You don't have to install anything on your PC or laptop to use it.

Note

In this module, you're using the Azure Cloud Shell, but you can also use the integrated Terminal in Visual Studio Code by selecting **Terminal** > **New Terminal**, then selecting **Powershell** in the drop-down in the top-left of the Terminal window.

Note

This exercise is optional. If you want to complete this exercise, you'll need to create an Azure subscription before you begin. If you don't have an Azure account or you don't want to create one at this time, you can read through the instructions so you understand the information that's being presented.

1. Open the [Azure Cloud Shell](https://shell.azure.com/). If it isn't already using PowerShell, select **PowerShell** from the drop-down menu, and then select **Confirm**.
2. Run the following command in Cloud Shell, and then press `Enter` to verify that your system is set up to use PowerShell. The `$PSVersionTable` verifies your installation.

   ```
   $PSVersionTable
   ```

   Your output resembles the following table:

   ```
    Name                           Value
    ----                           -----
    PSVersion                      7.3.6
    PSEdition                      Core
    GitCommitId                    7.3.6
    OS                             Linux 5.4.0-1058-azure #60~18.04.1-Ubuntu SMP Tue Aug 31 20:34:4â¦
    Platform                       Unix
    PSCompatibleVersions           {1.0, 2.0, 3.0, 4.0â¦}
    PSRemotingProtocolVersion      2.3
    SerializationVersion           1.1.0.1
    WSManStackVersion              3.0
   ```

   The output provides information about your PowerShell version, and your platform and edition.

   For information limited to your version of PowerShell, you can run a modified version of `$PSVersionTable`.
3. Run the following command in Cloud Shell, and then press `Enter`.

   ```
   $PSVersionTable.PSVersion
   ```

   Your output now resembles the following table:

   ```
   Major  Minor  Patch  PreReleaseLabel BuildLabel
   -----  -----  -----  --------------- ----------
   7      3      6
   ```

   This output gives you more details about your version of PowerShell.

Running `$PSVersionTable` results in output that looks like a table, but is actually an object. For this reason, you can use a period (`.`) to access a specific property, such as `PSVersion`.

---

> **Context**: Module (2/3): Introduction to PowerShell

### Unit (4/7): Locate commands

[Read in English](#)

# Locate commands

A *cmdlet* (pronounced "command-let") is a compiled command. A cmdlet can be developed in .NET or .NET Core and invoked as a command within PowerShell. Thousands of cmdlets are available in your PowerShell installation. The challenge lies in discovering what the cmdlets are and what they can do for you.

Cmdlets are named according to a verb-noun naming standard. This pattern can help you to understand what they do and how to search for them. It also helps cmdlet developers create consistent names. You can see the list of approved verbs by using the `Get-Verb` cmdlet. Verbs are organized according to activity type and function.

Here's a part of the output from running `Get-Verb`:

```
Verb        AliasPrefix Group          Description
----        ----------- -----          -----------
Add         a           Common         Adds a resource to a container, or attaâ¦
Clear       cl          Common         Removes all the resources from a contaiâ¦
```

This listing shows the verb and its description. Cmdlet developers should use an approved verb, and also ensure that the verb description fits their cmdlet's function.

Three core cmdlets allow you to delve into what cmdlets exist and what they do:

* **Get-Command**: The `Get-Command` cmdlet lists all of the available cmdlets on your system. Filter the list to quickly find the command you need.
* **Get-Help**: Run the `Get-Help` core cmdlet to invoke a built-in help system. You can also run an alias `help` command to invoke `Get-Help` but improve the reading experience by paginating the response.
* **Get-Member**: When you call a command, the response is an object that contains many properties. Run the `Get-Member` core cmdlet to drill down into that response and learn more about it.

## Locate commands by using Get-Command

When you run the `Get-Command` cmdlet in Cloud Shell, you get a list of every command that's installed in PowerShell. Because thousands of commands are installed, you need a way to filter the response so you can quickly locate the command that you need.

To filter the list, keep in mind the verb-noun naming standard for cmdlets. For example, in the `Get-Random` command, `Get` is the verb and `Random` is the noun. Use flags to target either the verb or the noun in the command you want. The flag you specify expects a value that's a string. You can add pattern-matching characters to that string to ensure you express that, for example, a flag's value should start or end with a certain string.

These examples show how to use flags to filter a command list:

* **-Noun**: The `-Noun` flag targets the part of the command name that's related to the noun. Here's a typical search for a command name using *alias* as the noun for which we're searching:

  ```
  Get-Command -Noun alias*
  ```

  This command searches for all cmdlets whose noun part starts with `alias`.
* **-Verb**: The `-Verb` flag targets the part of the command name that's related to the verb. You can combine the `-Noun` flag and the `-Verb` flag to create an even more detailed search query and type. Here's an example:

  ```
  Get-Command -Verb Get -Noun alias*
  ```

  Now you've narrowed the search to specify that the verb part needs to match `Get`, and the noun part needs to match `alias`.

---

> **Context**: Module (2/3): Introduction to PowerShell

### Unit (5/7): Exercise - Locate commands

[Read in English](#)

# Exercise - Locate commands

Note

In this unit, you use Azure Cloud Shell as a terminal. You can access Cloud Shell through the [Azure portal](https://portal.azure.com/) or the [Cloud Shell sign-in](https://shell.azure.com). You don't have to install anything on your PC or laptop to use it.

Here, you run commands that help you learn more about PowerShell. PowerShell isn't something you learn overnight; it's learned command by command. You can speed up your learning by effectively using the core cmdlets.

Note

This exercise is optional. If you want to complete this exercise, you'll need to create an Azure subscription before you begin. If you don't have an Azure account or you don't want to create one at this time, you can read through the instructions so you understand the information that's being presented.

## Locate a command

Locate commands by running the `Get-Command` cmdlet. This cmdlet helps you search all of the cmdlets installed on your system. Use flags to narrow down your search results to just the cmdlets that fit your scenario.

In this scenario, you're looking for a cmdlet that can help you work with files.

1. Run the command `Get-Command` with the flag `-Noun`. Specify `File*` to find anything related to files.

   ```
    Get-Command -Noun File*
   ```

   The response shows something similar to the following text:

   ```
   CommandType     Name                                               Version    Source
   -----------     ----                                               -------    ------
   Cmdlet          Get-FileHash                                       7.0.0.0    Microsoft.PowerShell.Utility
   Cmdlet          Out-File                                           7.0.0.0    Microsoft.PowerShell.Utility
   Cmdlet          Unblock-File                                       7.0.0.0    Microsoft.PowerShell.Utility
   ```

   The cmdlets `Get-FileHash`, `Out-File`, and `Unblock-File` all match your query. Now, you have a manageable response. To further filter the response, add the `-Verb` parameter to your query.
2. Run `Get-Command`. Specify the flags `-Verb` and `-Noun`.

   ```
   Get-Command -Verb Get -Noun File*
   ```

   The result is similar to the following output:

   ```
   CommandType     Name                                               Version    Source
   -----------     ----                                               -------    ------
   Cmdlet          Get-FileHash                                       7.0.0.0    Microsoft.PowerShell.Utility
   ```

   This time, only one record matches your search, because you specified both the `-Noun` parameter and the `-Verb` parameter.

Because the domain you work in is file management, you specified `File` as the noun. If you know what you want to do within that domain, you can specify `-Verb` parameters. By using one or possibly two parameters, you can quickly find the cmdlet you need.

---

> **Context**: Module (2/3): Introduction to PowerShell

### Unit (6/7): Module assessment

[Read in English](#)

# Module assessment

Choose the best response for each question.

1.

What's a correct way to locate a command in PowerShell?

Call `Get-Command 'name of command'`

Call `Find 'name of command'`

Call `Locate 'name of command'`

2.

How would you search for commands that deal with files?

Call `Get-Command -Verb File*`

Call `Get-Command -Noun File`

Call `Get-Command -Noun File*`

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/3): Introduction to PowerShell

### Unit (7/7): Summary

[Read in English](#)

# Summary

In this module, you started by learning what PowerShell is and what you can use it for. You explored its primary features and learned how to run your first commands. You then learned about compiled commands called cmdlets. You looked specifically at a command called `Get-Command` that helps you locate the command you need.

You should now have a good understanding of PowerShell, what it's used for, and how to use its commands efficiently.

Important

In the optional exercises for this module, you created resources by using your own Azure subscription. Clean up these resources so that you won't continue to be charged for them.

## Resources

* [Get started with PowerShell](/en-us/powershell/scripting/learn/ps101/01-getting-started?preserve-view=true&view=powershell-7.1&WT.mc_id=academic-16634-chnoring)

---


## Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

> **Context**: Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

### Unit (1/7): Introduction

[Read in English](#)

# Introduction

JSON Azure Resource Manager templates (ARM templates) allow you to specify your project's infrastructure in a declarative and reusable way. You can version and save the templates in the same source control as your development project.

Suppose you're managing a software team that's developing an inventory system for your partner companies. You plan to deploy this product to Azure, and let each partner company have its own solution. You plan to implement different policies for each deployment through different Azure storage accounts. You decide to use the practice of *infrastructure as code* by using ARM templates. This approach lets you track the different versions and ensure that your infrastructure deployments for each environment are consistent and flexible.

In this module, we introduce you to ARM template structure and let you practice creating and deploying an ARM template to Azure.

Note

Bicep is a language for defining your Azure resources. It has a simpler authoring experience than JSON, along with other features that help improve the quality of your infrastructure as code. We recommend that anyone new to infrastructure as code on Azure use Bicep instead of JSON. To learn about Bicep, see the [Fundamentals of Bicep](../../paths/fundamentals-bicep/) learning path.

## Learning objectives

In this module, you will:

* Implement a JSON ARM template by using Visual Studio Code.
* Declare resources and add flexibility to your template by adding parameters and outputs.

## Prerequisites

* Familiarity with Azure, including the Azure portal, subscriptions, resource groups, and resource definitions.
* An Azure account. You can get a free account [here](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
* [Visual Studio Code](https://code.visualstudio.com?azure-portal=true) installed locally.
* Either:
  + The latest [Azure CLI](/en-us/cli/azure/install-azure-cli?azure-portal=true) tools installed locally.
  + The latest [Azure PowerShell](/en-us/powershell/azure/install-az-ps?azure-portal=true) installed locally.

---

> **Context**: Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

### Unit (2/7): Explore Azure Resource Manager template structure

[Read in English](#)

# Explore Azure Resource Manager template structure

In this unit, you learn about using Azure Resource Manager templates (ARM templates) to implement infrastructure as code. You survey the sections of an ARM template, learn how to deploy your ARM template to Azure, and delve into detail on the *resources* section of the ARM template.

## What is infrastructure as code?

*Infrastructure as code* allows you to describe, through code, the infrastructure that you need for your application.

With infrastructure as code, you can maintain both your application code and everything you need to deploy your application in a central code repository. The advantages to infrastructure as code are:

* Consistent configurations
* Improved scalability
* Faster deployments
* Better traceability

This video explains infrastructure as code:

## What is an ARM template?

ARM templates are JavaScript Object Notation (JSON) files that define the infrastructure and configuration for your deployment. The template uses a *declarative syntax*. The declarative syntax is a way of building the structure and elements that outline what resources look like without describing the control flow. Declarative syntax is different than *imperative syntax*, which uses commands for the computer to perform. Imperative scripting focuses on specifying each step in deploying the resources.

ARM templates allow you to declare what you intend to deploy without having to write the sequence of programming commands to create it. In an ARM template, you specify the resources and the properties for those resources. [Azure Resource Manager](/en-us/azure/azure-resource-manager/management/overview?azure-portal=true) then uses that information to deploy the resources in an organized and consistent manner.

### Benefits of using ARM templates

ARM templates allow you to automate deployments and use the practice of infrastructure as code (IaC). The template code becomes part of your infrastructure and development projects. Just like application code, you can store the IaC files in a source repository and version it.

ARM templates are *idempotent*, which means you can deploy the same template many times and get the same resource types in the same state.

Resource Manager orchestrates deploying the resources so they're created in the correct order. When possible, resources are created in parallel, so ARM template deployments finish faster than scripted deployments.

![Diagram showing a mapping of the template processing procedure. There's only one call to process a template as opposed to several calls to process scripts.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/2-template-processing.png)

Resource Manager also has built-in validation. It checks the template before starting the deployment to make sure the deployment succeeds.

If your deployments become more complex, you can break your ARM templates into smaller, reusable components. You can link these smaller templates together at deployment time. You can also nest templates inside other templates.

In the Azure portal, you can review your deployment history and get information about the state of the deployment. The portal displays values for all parameters and outputs.

You can also integrate your ARM templates into continuous integration and continuous deployment (CI/CD) tools like [Azure Pipelines](https://azure.microsoft.com/services/devops/pipelines?azure-portal=true), which can automate your release pipelines for fast and reliable application and infrastructure updates. By using Azure DevOps and ARM template tasks, you can continuously build and deploy your projects.

### ARM template file structure

When you're writing an ARM template, you need to understand all the parts that make up the template and what they do. ARM template files are made up of the following elements:

| Element | Description |
| --- | --- |
| **schema** | A required section that defines the location of the JSON schema file that describes the structure of JSON data. The version number you use depends on the scope of the deployment and your JSON editor. |
| **contentVersion** | A required section that defines the version of your template (such as 1.0.0.0). You can use this value to document significant changes in your template to ensure you're deploying the right template. |
| **apiProfile** | An optional section that defines a collection of API versions for resource types. You can use this value to avoid having to specify API versions for each resource in the template. |
| **parameters** | An optional section where you define values that are provided during deployment. You can provide these values in a parameter file, by command-line parameters, or in the Azure portal. |
| **variables** | An optional section where you define values that are used to simplify template language expressions. |
| **functions** | An optional section where you can define [user-defined functions](/en-us/azure/azure-resource-manager/templates/template-user-defined-functions?azure-portal=true) that are available within the template. User-defined functions can simplify your template when complicated expressions are used repeatedly in your template. |
| **resources** | A required section that defines the actual items you want to deploy or update in a resource group or a subscription. |
| **output** | An optional section where you specify the values that are returned at the end of the deployment. |

## Deploy an ARM template to Azure

You can deploy an ARM template to Azure in one of the following ways:

* Deploy a local template
* Deploy a linked template
* Deploy in a continuous deployment pipeline

This module focuses on deploying a local ARM template. In future Learn modules, you learn how to deploy more complicated infrastructure and how to integrate with Azure Pipelines.

To deploy a local template, you need to have either [Azure PowerShell](/en-us/powershell/azure/install-az-ps) or the [Azure CLI](/en-us/cli/azure/install-azure-cli?azure-portal=true) installed locally.

First, sign in to Azure by using the Azure CLI or Azure PowerShell.

* [Azure CLI](#tabpanel_1_azure-cli)
* [PowerShell](#tabpanel_1_azure-powershell)

```
az login
```

```
Connect-AzAccount
```

Next, define your resource group. You can use an already-defined resource group or create a new one with the following command. You can obtain available location values from: `az account list-locations` (CLI) or `Get-AzLocation` (PowerShell). You can configure the default location using `az configure --defaults location=<location>`.

* [Azure CLI](#tabpanel_2_azure-cli)
* [PowerShell](#tabpanel_2_azure-powershell)

```
az group create \
  --name {name of your resource group} \
  --location "{location}"
```

```
New-AzResourceGroup `
  -Name {name of your resource group} `
  -Location "{location}"
```

To start a template deployment at the resource group, use either the Azure CLI command [az deployment group create](/en-us/cli/azure/deployment/group#az-deployment-group-create) or the Azure PowerShell command [New-AzResourceGroupDeployment](/en-us/powershell/module/az.resources/new-azresourcegroupdeployment).

Tip

The difference between `az deployment group create` and `az group deployment create` is that `az group deployment create` is an old command to be deprecated and will be replaced by `az deployment group create`. Therefore, we recommend using `az deployment group create` to deploy resources under the resource group scope.

Both commands require the resource group, the region, and the name for the deployment so you can easily identify it in the deployment history. For convenience, the exercises create a variable that stores the path to the template file. This variable makes it easier for you to run deployment commands, because you don't have to retype the path every time you deploy. Here's an example:

* [Azure CLI](#tabpanel_3_azure-cli)
* [PowerShell](#tabpanel_3_azure-powershell)

To run this deployment command, you must have the [latest version](/en-us/cli/azure/install-azure-cli) of Azure CLI.

```
templateFile="{provide-the-path-to-the-template-file}"
az deployment group create \
  --name blanktemplate \
  --resource-group myResourceGroup \
  --template-file $templateFile
```

```
$templateFile = "{provide-the-path-to-the-template-file}"
New-AzResourceGroupDeployment `
  -Name blanktemplate `
  -ResourceGroupName myResourceGroup `
  -TemplateFile $templateFile
```

Use linked templates to deploy complex solutions. You can break a template into many templates and deploy these templates through a main template. When you deploy the main template, it triggers the linked template's deployment. You can store and secure the linked template by using a SAS token.

A CI/CD pipeline automates the creation and deployment of development projects, which includes ARM template projects. The two most common pipelines used for template deployment are [Azure Pipelines](/en-us/training/paths/deploy-applications-with-azure-devops/?azure-portal=true) or [GitHub Actions](/en-us/training/paths/github-actions/?azure-portal=true).

More information on these two types of deployment is covered in other modules.

## Add resources to the template

To add a resource to your template, you need to know the resource provider and its types of resources. The syntax for this combination is in the form of *{resource-provider}/{resource-type}*. For example, to add a storage account resource to your template, you need the `Microsoft.Storage` resource provider. One of the types for this provider is `storageAccount`. So your resource type is displayed as `Microsoft.Storage/storageAccounts`. You can use a list of [resource providers for Azure services](/en-us/azure/azure-resource-manager/management/azure-services-resource-providers?azure-portal=true) to find the providers you need.

After you define the provider and resource type, you need to understand the properties for each resource type you want to use. For details, see [Define resources in Azure Resource Manager templates](/en-us/azure/templates?azure-portal=true). To find the resource, view the list in the left column. Notice that the properties are sorted by API version.

![Screenshot of a Microsoft documentation page showing the storage account documentation selected.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/2-resource-type-properties.png)

Here's an example of some of the listed properties from the Storage Accounts page:

![Screenshot of a Microsoft documentation page showing some of the storage account properties.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/2-storage-account-properties.png)

For our storage example, your template might look like this:

```
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
  "contentVersion": "1.0.0.1",
  "apiProfile": "",
  "parameters": {},
  "variables": {},
  "functions": [],
  "resources": [
    {
      "type": "Microsoft.Storage/storageAccounts",
      "apiVersion": "2025-01-01",
      "name": "learntemplatestorage123",
      "location": "westus",
      "sku": {
        "name": "Standard_LRS"
      },
      "kind": "StorageV2",
      "properties": {
        "supportsHttpsTrafficOnly": true
      }
    }
  ],
  "outputs": {}
}
```

---

> **Context**: Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

### Unit (3/7): Exercise - Create and deploy an Azure Resource Manager template

[Read in English](#)

# Exercise - Create and deploy an Azure Resource Manager template

In this exercise, you create an Azure Resource Manager (ARM) template, deploy it to Azure, and then update that ARM template to add parameters and outputs.

## Create an ARM template

1. Open Visual Studio Code and create a new file called *azuredeploy.json*.
2. Copy and paste the following code into the file.

   ```
   {
     "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
     "contentVersion": "1.0.0.0",
     "parameters": {},
     "functions": [],
     "variables": {},
     "resources": [],
     "outputs": {}
   }
   ```

   Notice that this file has all of the sections of an ARM template that we described in the previous unit.
3. Save the changes to the file by pressing `Ctrl+S`.

## Deploy the ARM template to Azure

To deploy this template to Azure, you need to sign in to your Azure account from the Visual Studio Code terminal. Be sure you have the [Azure CLI](/en-us/cli/azure/install-azure-cli) tools installed.

1. Select **Terminal > New Terminal** to open a terminal window.
2. If the command bar of the terminal window says **bash**, you have the right shell to work from and you can skip to the next section.

   1. If not, select the drop-down and choose **Select Default Profile**.

      ![Screenshot of the Visual Studio Code terminal window with bash in the drop-down.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-bash.png)
   2. Select **Git Bash**.

      ![Screenshot of the Visual Studio Code terminal window showing the select shell drop-down.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-select-shell-bash.png)
3. Change directory to the folder containing your ARM template file.

### Sign in to Azure

In the terminal window, run this command to sign in to Azure.

```
az login
```

In the browser window that opens, sign in to your account. After you sign in, a list of the subscriptions associated with this account displays in the terminal. The default subscription is marked with an asterisk (\*). If you have multiple subscriptions, select the subscription you want to use for this exercise.

### Create and set the default resource group

```
az group create --name <resource-group-name> --location <location>
```

Replace *<resource-group-name>* with a unique name for your resource group. Replace *<location>* with the Azure region closest to you. For example, use *eastus* for East US.

By setting the default resource group, you can omit that parameter from the Azure CLI commands in this exercise. To set the resource group, run the following command.

```
az configure --defaults group="<resource-group-name>"
```

Replace *<resource-group-name>* with your resource group name.

### Deploy the template to Azure

Run the following commands to deploy the ARM template to Azure. The ARM template doesn't have any resources yet, so there aren't any resources created. You should get a successful deployment.

```
templateFile="azuredeploy.json"
today=$(date +"%d-%b-%Y")
DeploymentName="blanktemplate-"$today

az deployment group create \
 --name $DeploymentName \
 --template-file $templateFile
```

The top section of the preceding code sets the Azure CLI variables, which include the path to the template file to deploy and the name of the deployment. The bottom section, `az deployment group create`, deploys the template to Azure. Notice that the deployment name is `blanktemplate` with the date as a suffix.

You should see `Running...` in the terminal.

To deploy this template to Azure, you need to sign in to your Azure account from the Visual Studio Code terminal. Be sure that Azure PowerShell Tools are installed from the Visual Studio Code Extensions.

1. In the command bar, select **Terminal > New Terminal** to open a PowerShell window.
2. If the command bar of the terminal window shows **PowerShell**, you have the right shell from which to work, and you can skip to the next section.

   ![Screenshot of the Visual Studio Code terminal window with the 'pwsh' terminal selected.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-pwsh.png)

   1. If not, select the down arrow and in the dropdown list select PowerShell. If that option is missing, then select **Select Default Profile**.
   2. In the input field, scroll down and select **PowerShell**.

      ![Screenshot of the Visual Studio Code terminal window showing the select shell drop-down.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-select-shell-powershell.png)
3. Change directory to the folder containing your ARM template files.

### Sign in to Azure by using Azure PowerShell

From the terminal in Visual Studio Code, run the following command to sign in to Azure. A browser opens so you can sign in to your account.

```
Connect-AzAccount
```

In the browser window that opens (the browser window could be opened behind the current window, minimize the current window to see it), sign in to your account. After you sign in, a list of the subscriptions associated with this account displays in the terminal. The default subscription is marked with an asterisk (\*). If you have multiple subscriptions, select the subscription you want to use for this exercise.

### Deploy the template to Azure

```
New-AzResourceGroup -Name <ResourceGroupName> -Location <Location>
```

Replace with a unique name for your resource group. Replace with the Azure region closest to you. For example, use eastus for East US.

By setting the default resource group, you can omit that parameter from the Azure CLI commands in this exercise. To set the resource group, run the following command.

```
Set-AzDefault -ResourceGroupName <ResourceGroupName>
```

replace *<ResourceGroupName>* with your resource group name.

Deploy the template to Azure by running the following commands. The ARM template doesn't have any resources yet, so there aren't any resources created.

```
$templateFile="azuredeploy.json"
$today=Get-Date -Format "MM-dd-yyyy"
$deploymentName="blanktemplate-"+"$today"
New-AzResourceGroupDeployment `
  -Name $deploymentName `
  -TemplateFile $templateFile
```

The top section of the preceding code sets Azure PowerShell variables, which includes the path to the deployment file and the name of the deployment. Then, the `New-AzResourceGroupDeployment` command deploys the template to Azure. Notice that the deployment name is `blanktemplate` with the date as a suffix.

When you deploy your ARM template to Azure, go to the [Azure portal](https://portal.azure.com?azure-portal=true).

1. In the resource menu, select **Resource groups**.
2. Select the resource group you created in this exercise.
3. On the **Overview** pane, you see that one deployment succeeded.

   ![Azure portal interface for the resource group overview with the deployments section showing that one succeeded.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-deployment-succeeded.png)
4. Select **1 Succeeded** to see the details of the deployment.

   ![Azure portal interface for the deployments with the one deployment listed and a succeeded status.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-blanktemplate.png)
5. Select `blanktemplate` to see what resources were deployed. In this case, it's empty because you didn't specify any resources in the template yet.

   ![Azure portal interface for the specific deployment with no resources listed.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-no-results.png)
6. Leave the page open in your browser so that you can check on deployments again.

## Add a resource to the ARM template

In the previous task, you learned how to create a blank template and deploy it. Now, you're ready to deploy an actual resource. In this task, you add an Azure storage account resource to the ARM template.

1. In the *azuredeploy.json* file in Visual Studio Code, update the file so it looks like:

   ```
   {
     "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
     "contentVersion": "1.0.0.0",
     "parameters": {},
     "functions": [],
     "variables": {},
     "resources": [
       {
         "type": "Microsoft.Storage/storageAccounts",
         "apiVersion": "2025-01-01",
         "name": "storageaccount1",
         "tags": {
           "displayName": "storageaccount1"
         },
         "location": "[resourceGroup().location]",
         "kind": "StorageV2",
         "sku": {
           "name": "Standard_LRS"
         }
       }
     ],
     "outputs": {}
   }
   ```
2. Change the values of the resource *name* and *displayName* to something unique (for example, **learnexercise12321**). This name must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens.
3. The resource location is set to the same location as the resource group where the resource is deployed. Leave the default here.
4. Save the file.

### Deploy the updated ARM template

Here, you change the name of the deployment to better reflect what this deployment does.

Run the following Azure CLI commands in the terminal. This snippet is the same code you used previously, but the name of the deployment is changed.

```
templateFile="azuredeploy.json"
today=$(date +"%d-%b-%Y")
DeploymentName="addstorage-"$today

az deployment group create \
  --name $DeploymentName \
  --template-file $templateFile
```

Run the following Azure PowerShell commands in the terminal. This snippet is the same code you used previously, but the name of the deployment is changed.

```
$templateFile="azuredeploy.json"
$today=Get-Date -Format "MM-dd-yyyy"
$deploymentName="addstorage-"+"$today"
New-AzResourceGroupDeployment `
  -Name $deploymentName `
  -TemplateFile $templateFile
```

### Check your deployment

1. When the deployment finishes, go back to the Azure portal in your browser. Go to your resource group, and you see that there are now **2 Succeeded** deployments. Select this link.

   Notice that both deployments are in the list.

   ![Screenshot of the Azure portal interface for the deployments with the two deployments listed and succeeded statuses.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-addstorage-deployment.png)
2. Select **addstorage**.

   ![Screenshot of the Azure portal interface for the specific deployment with one resource listed.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-show-resource-deployed.png)

Notice that the storage account is deployed.

---

> **Context**: Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

### Unit (4/7): Add flexibility to your Azure Resource Manager template by using parameters and outputs

[Read in English](#)

# Add flexibility to your Azure Resource Manager template by using parameters and outputs

In the last unit, you created an Azure Resource Manager (ARM) template and added an Azure storage account to it. You might notice that there's a problem with your template. The storage account name is hardcoded. You can only use this template to deploy the same storage account every time. To deploy a storage account with a different name, you have to create a new template, which isn't a practical way to automate your deployments. The storage account SKU is also hardcoded, which means you can't vary the type of storage account for different environments. Recall that in our scenario, each deployment might have a different type of storage account. You can make your template more reusable by adding a parameter for the storage account SKU.

In this unit, you learn about the *parameters* and *outputs* sections of the template.

## ARM-template parameters

ARM-template parameters let you customize the deployment by providing values that are tailored for a particular environment. For example, you pass in different values based on whether you're deploying to an environment for development, test, production, or others. For example, the previous template uses the *Standard\_LRS* storage account SKU. You can reuse this template for other deployments that create a storage account by making the name of the storage account SKU a parameter. Then, you pass in the name of the SKU you want for this particular deployment when the template is deployed. You can do this step either at the command line or by using a parameter file.

In the `parameters` section of the template, you specify which values you can input when you deploy the resources. You're limited to 256 parameters in a template. Parameter definitions can use most template functions.

The available properties for a parameter are:

```
"parameters": {
  "<parameter-name>": {
    "type": "<type-of-parameter-value>",
    "defaultValue": "<default-value-of-parameter>",
    "allowedValues": [
      "<array-of-allowed-values>"
    ],
    "minValue": <minimum-value-for-int>,
    "maxValue": <maximum-value-for-int>,
    "minLength": <minimum-length-for-string-or-array>,
    "maxLength": <maximum-length-for-string-or-array-parameters>,
    "metadata": {
      "description": "<description-of-the-parameter>"
    }
  }
}
```

The allowed types of parameters are:

* string
* secureString
* integers
* boolean
* object
* secureObject
* array

### Recommendations for using parameters

Use parameters for settings that vary according to the environment; for example, SKU, size, or capacity. Also use parameters for resource names that you want to specify yourself for easy identification or to comply with internal naming conventions. Provide a description for each parameter, and use default values whenever possible.

For security reasons, never hardcode or provide default values for usernames and/or passwords in templates. Always use parameters for usernames and passwords (or secrets). Use *secureString* for all passwords and secrets. If you pass sensitive data in a JSON object, use the *secureObject* type. Template parameters with *secureString* or *secureObject* types can't be read or harvested after the deployment of the resource.

### Use parameters in an ARM template

In the parameters section of the ARM template, specify the parameters that you can input when you deploy the resources. You're limited to 256 parameters in a template.

Here's an example of a template file with a parameter for the storage-account SKU defined in the template's `parameters` section. You can provide a default for the parameter to be used if no value is specified at execution.

```
"parameters": {
  "storageAccountType": {
    "type": "string",
    "defaultValue": "Standard_LRS",
    "allowedValues": [
      "Standard_LRS",
      "Standard_GRS",
      "Standard_ZRS",
      "Premium_LRS"
    ],
    "metadata": {
      "description": "Storage Account type"
    }
  }
}
```

Then, use the parameter in the resource definition. The syntax is `[parameters('name of the parameter')]`. Then, when you deploy you use the `parameters` function. In the next module, you learn more about functions.

```
"resources": [
  {
    "type": "Microsoft.Storage/storageAccounts",
    "apiVersion": "2025-01-01",
    "name": "learntemplatestorage123",
    "location": "[resourceGroup().location]",
    "sku": {
      "name": "[parameters('storageAccountType')]"
    },
    "kind": "StorageV2",
    "properties": {
      "supportsHttpsTrafficOnly": true
    }
  }
]
```

When you deploy the template, you can provide a value for the parameter. Notice the last line in the following command:

* [Azure CLI](#tabpanel_1_azure-cli)
* [PowerShell](#tabpanel_1_azure-powershell)

```
templateFile="azuredeploy.json"
az deployment group create \
  --name testdeployment1 \
  --template-file $templateFile \
  --parameters storageAccountType=Standard_LRS
```

```
$templateFile="azuredeploy.json"
New-AzResourceGroupDeployment `
  -Name testdeployment1 `
  -TemplateFile $templateFile `
  -storageAccountType Standard_LRS
```

## ARM template outputs

In your ARM template's outputs section, you can specify the values that are returned after a successful deployment. Here are the elements that make up the outputs section.

```
"outputs": {
  "<output-name>": {
    "condition": "<boolean-value-whether-to-output-value>",
    "type": "<type-of-output-value>",
    "value": "<output-value-expression>",
    "copy": {
      "count": <number-of-iterations>,
      "input": <values-for-the-variable>
    }
  }
}
```

| Element | Description |
| --- | --- |
| **output-name** | Must be a valid JavaScript identifier. |
| **condition** | (Optional) A Boolean value that indicates whether this output value is returned. When true, the value is included in the output for the deployment. When false, the output value is skipped for this deployment. When not specified, the default value is true. |
| **type** | The type of the output value. |
| **value** | (Optional) A template language expression to be evaluated and returned as an output value. |
| **copy** | (Optional) Copy is used to return more than one value for an output. |

### Use outputs in an ARM template

Here's an example to output the storage account's endpoints:

```
"outputs": {
  "storageEndpoint": {
    "type": "object",
    "value": "[reference('learntemplatestorage123').primaryEndpoints]"
  }
}
```

Notice the `reference` part of the expression. This function gets the runtime state of the storage account.

## Deploy an ARM template again

Recall that ARM templates are *idempotent*, which means you can deploy the template to the same environment again, and if nothing changes in the template, nothing changes in the environment. If a change is made to the template (for example, you change a parameter value), only that change is deployed. Your template can contain all of the resources you need for your Azure solution, and you can safely execute a template again. Resources are created only if they don't already exist, and updated only if there's a change.

---

> **Context**: Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

### Unit (5/7): Exercise - Add parameters and outputs to your Azure Resource Manager template

[Read in English](#)

# Exercise - Add parameters and outputs to your Azure Resource Manager template

In this exercise, you add a parameter to define the Azure storage account name during deployment. Then, you add a parameter to define which storage-account SKUs are allowed, and define which one to use for this deployment. You also add usefulness to the Azure Resource Manager template (ARM template) by adding an output that you can use later in the deployment process.

## Create parameters for the ARM template

Here, you make your ARM template more flexible by adding parameters that can be set at runtime. Create a parameter for the `storageName` value.

1. In the *azuredeploy.json* file in Visual Studio Code, update `"parameters":{},`, so it looks like:

   ```
   "parameters": {
     "storageName": {
       "type": "string",
       "minLength": 3,
       "maxLength": 24,
       "metadata": {
         "description": "The name of the Azure storage resource"
       }
     }
   },
   ```

   To format the JSON file correctly, press `Alt+Shift+F`.
2. Use the new parameter in the `resources` block in both the `name` and `displayName` values. The entire file looks like this code example:

   ```
   {
     "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
     "contentVersion": "1.0.0.0",
     "parameters": {
       "storageName": {
         "type": "string",
         "minLength": 3,
         "maxLength": 24,
         "metadata": {
           "description": "The name of the Azure storage resource"
         }
       }
     },
     "functions": [],
     "variables": {},
     "resources": [
       {
         "type": "Microsoft.Storage/storageAccounts",
         "apiVersion": "2025-01-01",
         "name": "[parameters('storageName')]",
         "tags": {
           "displayName": "[parameters('storageName')]"
         },
         "location": "[resourceGroup().location]",
         "kind": "StorageV2",
         "sku": {
           "name": "Standard_LRS"
         }
       }
     ],
     "outputs": {}
   }
   ```
3. Save the file.

### Deploy the parameterized ARM template

Here, you change the name of the deployment to better reflect what this deployment does and fill in a value for the new parameter.

Run the following Azure CLI commands in the terminal. This script is identical to the one you used Previously, except the deployment name has been changed. Enter a unique value for the `storageName` parameter. It must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens. You can reuse the unique name you created in the previous unit; if you do, Azure will update the existing resource instead of creating a new one.

```
templateFile="azuredeploy.json"
today=$(date +"%d-%b-%Y")
DeploymentName="addnameparameter-"$today

az deployment group create \
  --name $DeploymentName \
  --template-file $templateFile \
  --parameters storageName={your-unique-name}
```

Run the following Azure PowerShell commands in the terminal. This script is identical to the one you used earlier, except the deployment name has been changed. Enter a unique value for the `storageName` parameter. It must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens. You can reuse the unique name you created in the previous unit; if you do, Azure will update the existing resource instead of creating a new one.

```
$templateFile="azuredeploy.json"
$today=Get-Date -Format "MM-dd-yyyy"
$deploymentName="addnameparameter-"+"$today"
New-AzResourceGroupDeployment `
  -Name $deploymentName `
  -TemplateFile $templateFile `
  -storageName {your-unique-name}
```

### Check your deployment

1. When the deployment finishes, go back to the Azure portal in your browser. Go to your resource group, and see that there are now **3 Succeeded** deployments. Select this link.

   Notice that all three deployments are in the list.
2. Explore the *addnameparameter* deployment as you did previously.

### Add another parameter that limits allowed values

Here, you use parameters to limit the values allowed for a parameter.

1. Add a new parameter named `storageSKU` to the `parameters` section of the *azuredeploy.json* file.

   ```
   // This is the allowed values for an Azure storage account
   "storageSKU": {
      "type": "string",
      "defaultValue": "Standard_LRS",
      "allowedValues": [
        "Standard_LRS",
        "Standard_GRS",
        "Standard_RAGRS",
        "Standard_ZRS",
        "Premium_LRS",
        "Premium_ZRS",
        "Standard_GZRS",
        "Standard_RAGZRS"
      ]
    }
   ```

   The first line is a comment. ARM templates support `//` and `/* */` comments.
2. Update **resources** to use the `storageSKU` parameter. If you take advantage of IntelliSense in Visual Studio Code, it makes this step easier.

   ```
   "sku": {
        "name": "[parameters('storageSKU')]"
      }
   ```

   The entire file looks like this code example:

   ```
   {
     "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
     "contentVersion": "1.0.0.0",
     "parameters": {
       "storageName": {
         "type": "string",
         "minLength": 3,
         "maxLength": 24,
         "metadata": {
           "description": "The name of the Azure storage resource"
         }
       },
       "storageSKU": {
         "type": "string",
         "defaultValue": "Standard_LRS",
         "allowedValues": [
           "Standard_LRS",
           "Standard_GRS",
           "Standard_RAGRS",
           "Standard_ZRS",
           "Premium_LRS",
           "Premium_ZRS",
           "Standard_GZRS",
           "Standard_RAGZRS"
         ]
       }
     },
     "functions": [],
     "variables": {},
     "resources": [
       {
         "type": "Microsoft.Storage/storageAccounts",
         "apiVersion": "2025-01-01",
         "name": "[parameters('storageName')]",
         "tags": {
           "displayName": "[parameters('storageName')]"
         },
         "location": "[resourceGroup().location]",
         "kind": "StorageV2",
         "sku": {
           "name": "[parameters('storageSKU')]"
         }
       }
     ],
     "outputs": {}
   }
   ```
3. Save the file.

### Deploy the ARM template

Here, you deploy successfully by using a `storageSKU` parameter that's in the allowed list. Then, you try to deploy the template by using a `storageSKU` parameter that isn't in the allowed list. The second deployment fails as expected.

1. Deploy the template by running the following commands. Fill in a unique name for the `storageName` parameter. It must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens. You can reuse the unique name you created in the previous unit; if you do, Azure will update the existing resource instead of creating a new one.

   ```
   templateFile="azuredeploy.json"
   today=$(date +"%d-%b-%Y")
   DeploymentName="addSkuParameter-"$today

   az deployment group create \
     --name $DeploymentName \
     --template-file $templateFile \
     --parameters storageSKU=Standard_GRS storageName={your-unique-name}
   ```

   Allow this deployment to finish. This deployment succeeds as expected. Your list of allowed values, prevents your template's users from passing in parameter values that don't work for the resource. Let's see what happens when you provide an invalid SKU.
2. Run the following commands to deploy the template with a parameter that isn't allowed. Here, you changed the `storageSKU` parameter to **Basic**. Fill in a unique name for the `storageName` parameter. It must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens. You can reuse the unique name you created in the previous unit; if you do, Azure will update the existing resource instead of creating a new one.

   ```
   templateFile="azuredeploy.json"
   today=$(date +"%d-%b-%Y")
   DeploymentName="addSkuParameter-"$today

   az deployment group create \
     --name $DeploymentName \
     --template-file $templateFile \
     --parameters storageSKU=Basic storageName={your-unique-name}
   ```

   This deployment fails. Notice the error.

   ![Screenshot of the Terminal window showing the deployment validation error.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-deploy-validation-failed.png)

1. Deploy the template by running the following commands. Fill in a unique name for the `storageName` parameter. It must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens. You can reuse the unique name you created in the previous unit; if you do, Azure will update the existing resource instead of creating a new one.

   ```
   $today=Get-Date -Format "MM-dd-yyyy"
   $deploymentName="addSkuParameter-"+"$today"
   New-AzResourceGroupDeployment `
     -Name $deploymentName `
     -TemplateFile $templateFile `
     -storageName {your-unique-name} `
     -storageSKU Standard_GRS
   ```

   Allow this deployment to finish. This deployment succeeds as expected. Your list of allowed values, prevents your template's users from passing in parameter values that don't work for the resource. Let's see what happens when you provide an invalid SKU.
2. Run the following commands to deploy the template with a parameter that isn't allowed. Here, you changed the `storageSKU` parameter to **Basic**. Fill in a unique name for the `storageName` parameter. It must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens. You can reuse the unique name you created in the previous unit; if you do, Azure will update the existing resource instead of creating a new one.

   ```
   $today=Get-Date -Format "MM-dd-yyyy"
   $deploymentName="addSkuParameter-"+"$today"
   New-AzResourceGroupDeployment `
     -Name $deploymentName `
     -TemplateFile $templateFile `
     -storageName {your-unique-name} `
     -storageSKU Basic
   ```

   This deployment fails. Notice the error.

   ![Screenshot of the Terminal window showing the deployment validation error.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-deploy-validation-failed.png)

## Add output to the ARM template

Here, you add to the `outputs` section of the ARM template to output the endpoints for the storage account resource.

1. In the *azuredeploy.json* file in Visual Studio Code, update `"outputs":{},` so it looks like:

   ```
   "outputs": {
     "storageEndpoint": {
       "type": "object",
       "value": "[reference(parameters('storageName')).primaryEndpoints]"
     }
   }
   ```
2. Save the file.

### Deploy the ARM template with an output

Here, you deploy the template and see the endpoints output as JSON. You need to fill in a unique name for the `storageName` parameter. It must be globally unique across Azure, contain 3 to 24 characters, and include only lowercase letters, numbers, and hyphens. You can reuse the unique name you created in the previous unit; if you do, Azure will update the existing resource instead of creating a new one.

1. Deploy the template by running the following commands. Be sure to replace *{your-unique-name}* with a string unique to you.

   ```
   templateFile="azuredeploy.json"
   today=$(date +"%d-%b-%Y")
   DeploymentName="addoutputs-"$today

   az deployment group create \
     --name $DeploymentName \
     --template-file $templateFile \
     --parameters storageSKU=Standard_LRS storageName={your-unique-name}
   ```

   Notice the output.

   ![Screenshot of the Terminal window showing the primary endpoints output as JSON.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-add-output-result.png)

1. Deploy the template by running the following commands. Be sure to replace *{your-unique-name}* with a string unique to you.

   ```
   $today=Get-Date -Format "MM-dd-yyyy"
   $deploymentName="addOutputs-"+"$today"
   New-AzResourceGroupDeployment `
     -Name $deploymentName `
     -TemplateFile $templateFile `
     -storageName {your-unique-name} `
     -storageSKU Standard_LRS
   ```

   Notice the output.

   ![Screenshot of the Terminal window showing the primary endpoints output as JSON.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-add-output-result.png)

### Check your output deployment

In the Azure portal, go to your *addOutputs* deployment. You can find your output there as well.

![Screenshot of the Azure portal showing the output selection in the left menu.](https://learn.microsoft.com/en-us/training/modules/create-azure-resource-manager-template-vs-code/media/3-portal-outputs.png)

---

> **Context**: Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

### Unit (6/7): Module assessment

[Read in English](#)

# Module assessment

Choose the best response for each question.

## Check your knowledge

1.

What is an Azure Resource Manager template?

A series of Azure CLI commands to deploy infrastructure to Azure.

A JavaScript Object Notation (JSON) file that defines the infrastructure and configuration for your deployment.

A script held in Azure Resource Manager to manage your Azure storage account.

2.

Which one of these choices is *not* an element of an Azure Resource Manager template?

`idempotent`

`schema`

`parameters`

3.

Azure Resource Manager templates are idempotent. This means that if you run a template with no changes a second time:

Azure Resource Manager deploys new resources as copies of the previously deployed resources.

Azure Resource Manager doesn't make any changes to the deployed resources.

Azure Resource Manager deletes the previously deployed resources and redeploys them.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/3): Deploy Azure infrastructure by using JSON ARM templates

### Unit (7/7): Summary

[Read in English](#)

# Summary

In this module, you learned about Azure Resource Manager templates (ARM templates) and used them to deploy a storage account to Azure. You made the template more flexible by adding parameters and got output from the execution of the template.

In summary, you:

* Implemented an ARM template by using Visual Studio Code.
* Declared resources and added flexibility to your template by adding resources, parameters, and outputs.



## Learn more

To learn more, check out the following articles:

* [Download Azure Resource Manager Tools for Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=msazurermtools.azurerm-vscode-tools&azure-portal=true)
* [Understand the structure and syntax of ARM templates](/en-us/azure/azure-resource-manager/templates/template-syntax?azure-portal=true)
* [Learn about Azure Resource Manager](/en-us/azure/azure-resource-manager/management/overview?azure-portal=true)
* [How to install the Azure CLI](/en-us/cli/azure/install-azure-cli?azure-portal=true)
* [How to install Azure PowerShell](/en-us/powershell/azure/install-az-ps?azure-portal=true)
* [Learn about resource providers for Azure services](/en-us/azure/azure-resource-manager/management/azure-services-resource-providers?azure-portal=true)
* [Define resources in Azure Resource Manager templates](/en-us/azure/templates?azure-portal=true)
* [Learn about Outputs in Azure Resource Manager templates](/en-us/azure/azure-resource-manager/templates/template-outputs?tabs=azure-powershell)
* [Learn about Parameters in Azure Resource Manager templates](/en-us/azure/azure-resource-manager/templates/template-parameters?azure-portal=true)

---

