# 🤖 Byte – AI Infrastructure Assistant

![Status](https://img.shields.io/badge/Status-Under%20Development-orange)
![Python](https://img.shields.io/badge/Python-Planned-blue)
![PowerShell](https://img.shields.io/badge/PowerShell-Planned-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20Server-green)

## Overview

Byte is a personal IT infrastructure project designed to combine traditional system administration, infrastructure monitoring, automation and artificial intelligence.

The goal is to build an intelligent assistant that helps IT professionals identify infrastructure issues, understand potential root causes and receive actionable troubleshooting recommendations.

The project will be developed and tested in a dedicated Hyper-V home lab environment.

## Project Objectives

- Automate routine infrastructure health checks.
- Monitor Windows Server resources and services.
- Detect potential infrastructure failures.
- Analyze system events using AI.
- Generate troubleshooting recommendations.
- Reduce repetitive manual administrative tasks.
- Improve incident documentation and reporting.

## Planned Features

| Feature | Status |
|---------|--------|
| Server Availability Monitoring | Planned |
| CPU and Memory Monitoring | Planned |
| Disk Space Monitoring | Planned |
| DNS Service Monitoring | Planned |
| DHCP Service Monitoring | Planned |
| Active Directory Health Checks | Planned |
| Windows Event Log Analysis | Planned |
| AI-Powered Diagnostics | Planned |
| Automated Health Reports | Planned |
| Interactive Dashboard | Planned |

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application logic and automation |
| PowerShell | Windows infrastructure data collection |
| Windows Server | Infrastructure environment |
| Hyper-V | Virtualization and testing |
| Active Directory | Identity management testing |
| Ollama | Proposed local AI integration |
| Streamlit | Proposed monitoring dashboard |
| GitHub | Version control and documentation |

## Planned Architecture

1. Infrastructure data collection using PowerShell.
2. Data processing and validation using Python.
3. Detection of abnormal system conditions.
4. AI-assisted analysis of sanitized diagnostic data.
5. Generation of troubleshooting recommendations.
6. Visualization through an interactive dashboard.

## AI Integration

Byte will use AI to assist with:

- Interpreting Windows Event Logs.
- Identifying potential root causes.
- Explaining infrastructure errors.
- Suggesting troubleshooting steps.
- Generating incident summaries.
- Prioritizing detected issues.

AI-generated recommendations will require human review.

The initial version will operate in read-only mode without automatically modifying infrastructure.

## Home Lab Environment

The project builds upon my existing personal IT lab, which includes:

- Microsoft Hyper-V
- Windows Server
- Active Directory Domain Services
- DNS and DHCP
- Group Policy Management
- Windows 11 Client
- Virtual Networking
- Cisco Networking Equipment

## Example Scenario

### DNS Service Failure

A monitored Windows Server has a stopped DNS service.

Expected workflow:

1. Detect the stopped service.
2. Collect relevant system events.
3. Analyze the available diagnostic information.
4. Identify possible causes using AI.
5. Recommend troubleshooting actions.
6. Generate an incident report.

This scenario is planned for validation during development.

## Development Roadmap

- [x] Project concept and objectives
- [x] GitHub repository initialization
- [x] Initial architecture planning
- [ ] Development environment setup
- [ ] PowerShell monitoring scripts
- [ ] Python automation engine
- [ ] AI model integration
- [ ] Dashboard development
- [ ] Infrastructure failure simulations
- [ ] Testing and validation
- [ ] Final documentation and demonstration

## Security and Privacy

- Dedicated personal lab environment.
- No production or confidential organizational data.
- No hardcoded credentials or API keys.
- Sanitized diagnostic information.
- Read-only monitoring during initial development.
- Human approval for remediation actions.

## Project Status

🚧 Under active development.

Implementation, screenshots, technical documentation and demonstration results will be added as development progresses.

## Author

**Aviel Larea**

IT Professional | System Administration | Networking | Infrastructure | Automation

[LinkedIn](https://www.linkedin.com/in/aviel-larea-ba20a6282)

[GitHub](https://github.com/Aviel032)
