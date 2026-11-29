# DeveloperPortfolio

A beginner-friendly developer portfolio project showcasing Linux system administration, Bash scripting, system information gathering, backup automation, and basic developer resources.

## Project Overview

DeveloperPortfolio is a CS Capstone project developed using Kali Linux. It demonstrates basic Linux commands, shell scripting, system monitoring, and GitHub version control.

## Features

- **System Information:** Collects operating system, kernel, CPU, memory, disk, network, and uptime information.
- **Automated Backup:** Creates compressed `.tar.gz` archives of the project.
- **Linux Commands:** Documents useful Linux commands and their outputs.
- **API Resources:** Includes sample API documentation and JSON data.
- **Learning Roadmap:** Provides a roadmap for learning development skills.
- **GitHub Integration:** Uses Git for project version control.

## Technologies Used

- Kali Linux
- Bash Shell Scripting
- HTML
- Git
- GitHub
- Markdown
- JSON

## Project Structure

```text
DeveloperPortfolio/
│
├── API/
│   ├── api_summary.md
│   ├── github_profile.json
│   └── sample_posts.json
│
├── Backups/
│
├── Linux/
│   ├── commands_output.txt
│   └── system_profile.md
│
├── Portfolio/
│   └── learning_roadmap.md
│
├── Screenshots/
│
├── ShellScripts/
│   ├── backup.sh
│   ├── sysinfo.sh
│   └── sysinfo_output.txt
│
├── index.html
├── README.md
└── .gitignore
```

## Shell Scripts

### 1. System Information Script

`sysinfo.sh` collects important system information, including CPU, memory, disk usage, network details, and system uptime.

Run:

```bash
./ShellScripts/sysinfo.sh
```

### 2. Backup Script

`backup.sh` creates a compressed backup of the project while excluding Git repository data and existing backups.

Run:

```bash
./ShellScripts/backup.sh
```

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/TJ1Cyber/DeveloperPortfolio.git
```

Navigate into the project:

```bash
cd DeveloperPortfolio
```

Run the system information script:

```bash
chmod +x ShellScripts/sysinfo.sh
./ShellScripts/sysinfo.sh
```

Run the backup script:

```bash
chmod +x ShellScripts/backup.sh
./Shell

