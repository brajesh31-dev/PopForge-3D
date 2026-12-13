# Security policy

Report vulnerabilities using GitHub private vulnerability reporting if enabled, or contact the maintainer privately. Include the commit, affected dependency or component, impact and reproduction details; do not include credentials or real user data. Do not publish exploit details in public issues before coordination.

The standalone app does not require an account or server API. Development dependencies and the optional server build still require patching. Dependabot tracks npm and Actions updates; CI checks npm audit and CodeQL. Do not interpret a passing scan as proof that no vulnerabilities exist. A release is blocked on high or critical audit findings until resolved and verified.
