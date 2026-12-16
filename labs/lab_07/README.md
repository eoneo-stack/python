# Python Conditional Statements Lab

**Date:** 16 December 2026  
**Stage:** Python Fundamentals  
**Lab file:** `conditions.py`  
**Independent challenge:** `conditions_hands_on.py`

---

# 1. Introduction

Conditional statements are one of the fundamental mechanisms through which programs make decisions.

A program doesn't always execute every instruction in the same way. Sometimes it needs to evaluate a situation, determine whether a particular requirement has been satisfied, and choose what to do next.

For example:

- An application checks whether a user is authenticated before granting access.
- An AI agent checks whether a requested tool exists before attempting to execute it.
- A machine learning system evaluates prediction confidence before accepting a result.
- A deployment system checks whether testing and security requirements have been satisfied before allowing deployment.
- An information system determines whether a user has the necessary permissions to perform an operation.

These are all examples of conditional decision-making.

In Python, conditional statements allow us to express these decisions through conditions and execution branches.

The purpose of this lab was to understand how Python evaluates conditions, how different conditional structures work, and how they can be combined to represent practical engineering decisions.

## Learning objectives

By the end of this lab, the objectives were to understand:

1. How Python evaluates a condition.
2. How Boolean values and comparison expressions influence decisions.
3. How to use `if`, `else`, and `elif`.
4. How to combine conditions using `and`, `or`, and `not`.
5. How nested conditions establish decision dependencies.
6. How Python evaluates ordinary values through truthiness and falsiness.
7. How to translate practical requirements into conditional logic.
8. How to design meaningful decision structures rather than simply writing conditions that execute.

---

# 2. Understanding Conditional Statements

## 2.1 What is a condition?

A condition is an expression that Python evaluates to determine whether a particular branch of code should execute.

Consider:

`account_balance > 0`

This expression compares an account balance against zero.

Depending on the value of `account_balance`, Python evaluates the expression to either `True` or `False`.

For example:

- If the balance is 500, the expression evaluates to `True`.
- If the balance is 0, the expression evaluates to `False`.

A conditional statement uses that evaluation to determine what happens next.

## 2.2 Boolean values

Python has a Boolean data type called `bool`.

It has two possible values:

- `True`
- `False`

Boolean values are particularly important in conditional logic because they represent the outcomes of decisions.

For example:

`security_verified = True`

This variable stores a Boolean value indicating that a security verification has passed.

We can evaluate it directly:

`if security_verified:`

Python checks the value stored in the variable. Because the value is `True`, the conditional block executes.

An important distinction is that Python does not need us to write:

`if security_verified == True:`

The direct Boolean condition is sufficient.

## 2.3 Comparison expressions

Conditions do not have to use Boolean variables directly.

They can also use expressions that produce Boolean results.

Common comparison operators include:

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

For example:

`if prediction_confidence >= 0.85:`

Python evaluates the comparison and determines whether the prediction confidence meets the threshold.

The comparison produces a Boolean result, which Python uses to decide whether the block should execute.

This gives us an important relationship:

**Values → Expressions → Boolean evaluation → Conditional execution.**

## 2.4 Membership conditions

Python also provides the membership operator `in`.

It checks whether an element exists within a collection or sequence.

For example:

`if "@" in request_email:`

This checks whether the `@` character appears in the supplied email string.

Membership testing can be useful for checking:

- Whether a requested tool exists in a collection of registered tools.
- Whether a user has a particular role.
- Whether a supported file extension is present.
- Whether an input contains a required character.

However, finding a character in an email address does not establish that the email address is valid.

This introduces an important engineering distinction:

**Passing an individual condition does not necessarily mean that an entire business requirement has been satisfied.**

---

# 3. The Main Conditional Structures

## 3.1 The `if` statement

The `if` statement introduces a condition.

Python evaluates that condition and executes its indented block when the result is truthy.

General structure:

`if condition:`

The indented instructions belong to that conditional block.

The `if` statement is useful whenever an operation should only happen when a particular requirement is satisfied.

Examples include:

- Checking whether a user is authenticated.
- Determining whether a model prediction meets a confidence threshold.
- Checking whether a deployment is ready.
- Determining whether an application should display a particular interface element.

## 3.2 The `else` statement

The `else` statement provides an alternative execution branch.

It executes when the preceding `if` condition evaluates to falsy.

General structure:

`if condition:`

`else:`

An `else` statement does not introduce a new condition.

It handles the alternative outcome of the preceding conditional structure.

For example, an authentication system can grant access when credentials are correct and deny access otherwise.

Only one of those two branches executes.

## 3.3 The `elif` statement

`elif` means *else if*.

It allows a program to evaluate additional conditions when preceding conditions have failed.

General structure:

`if condition_one:`

`elif condition_two:`

`elif condition_three:`

`else:`

Python evaluates these conditions in order.

Once a condition evaluates to truthy, its corresponding block executes and the remaining branches are skipped.

This makes `elif` useful when a program must distinguish between several possible states.

Examples:

- Classifying task priority as high, medium or low.
- Determining a user's access level.
- Categorizing a machine learning prediction.
- Selecting an application workflow based on the current status.

An important design consideration is that the order of conditions matters.

If a condition is too broad or an expected case is missing, the program may execute a valid Python branch that represents the wrong business decision.

---

# 4. Combining Conditions with Logical Operators

Python provides logical operators for combining or reversing conditions.

## 4.1 The `and` operator

`and` requires both conditions to evaluate as truthy.

For Boolean operands:

| Condition A | Condition B | Result |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

Example:

`if account_active and password_correct:`

Both authentication requirements must be satisfied.

This is useful when an operation depends on multiple requirements being met simultaneously.

## 4.2 The `or` operator

`or` requires at least one condition to evaluate as truthy.

| Condition A | Condition B | Result |
|---|---|---|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

Example:

`if critical_error or service_unavailable:`

An alert should be triggered if either condition is satisfied.

## 4.3 The `not` operator

`not` reverses a condition's truth value.

| Original value | Result of `not` |
|---|---|
| True | False |
| False | True |

Example:

`if not account_flagged:`

The condition is truthy when the account is not flagged.

`not` is particularly useful when expressing requirements that describe something that must not happen.

## 4.4 Combining logical operators

Logical operators can be combined to express more complex requirements.

For example:

`if prediction_confidence >= 0.85 and not prediction_flagged:`

This requires two things:

1. Prediction confidence must meet the minimum threshold.
2. The prediction must not be flagged.

The condition represents a combination of a comparison expression and a negated Boolean condition.

This is a common pattern in engineering systems because real decisions often depend on multiple independent requirements.

---

# 5. Nested Conditional Statements

Nested conditions are conditional statements placed inside other conditional blocks.

They allow us to represent dependencies between decisions.

Consider an authentication and authorization workflow:

1. First, determine whether the user is authenticated.
2. If authentication succeeds, determine whether the user has the required permission.
3. If permission is granted, allow the operation.
4. Otherwise, deny access.

The permission check is nested inside the authentication condition.

This matters because checking permissions before establishing the user's identity would not make sense in that workflow.

The same structure applies to an AI agent:

1. Check whether a requested tool exists.
2. If it exists, check whether it is available.
3. If available, proceed with execution.
4. Otherwise, handle the unavailable tool.

Nested conditions therefore communicate more than indentation. They express relationships between decisions.

## Why nesting matters

Nesting is useful when:

- One decision depends on another.
- A later check should only happen after an earlier requirement succeeds.
- Different failure conditions require different responses.
- A workflow has clearly defined decision stages.

However, excessive nesting can make programs difficult to understand.

The objective is not to nest everything. It is to use nesting when the underlying decision process genuinely has dependencies.

---

# 6. Truthiness and Falsiness

One of the important discoveries in this lab was that Python can evaluate ordinary values directly as conditions.

A condition does not always need an explicitly declared Boolean variable or a comparison expression.

Python evaluates many values according to their truth value.

These are commonly described as:

- **Truthy:** Values that Python treats as `True` in a conditional context.
- **Falsy:** Values that Python treats as `False` in a conditional context.

## 6.1 Strings

| Value | Truthiness |
|---|---|
| `""` | Falsy |
| `"dark"` | Truthy |
| `"light"` | Truthy |
| `" "` | Truthy |

An empty string is falsy.

A non-empty string is truthy, even if it contains only whitespace.

## 6.2 Lists

| Value | Truthiness |
|---|---|
| `[]` | Falsy |
| `["Dashboard"]` | Truthy |

An empty list is falsy, while a list containing elements is truthy.

This is useful when checking whether a collection contains any items.

## 6.3 Numbers

| Value | Truthiness |
|---|---|
| `0` | Falsy |
| `1` | Truthy |
| `-1` | Truthy |

Zero is falsy.

Any non-zero number is truthy, including negative numbers.

This also highlights a distinction between Python evaluation and business validation.

Python considers `-1` truthy. However, an application managing item quantities may still consider a negative quantity invalid.

Truthiness does not replace business-rule validation.

## 6.4 Truthiness in practical applications

Consider:

`if selected_workspace:`

This checks whether a selected workspace value is truthy.

It can be useful for determining whether the user supplied a value.

However, it does not establish whether the workspace is valid, authorized or available.

Those requirements need their own checks.

---

# 7. Experiment Progression and Discoveries

This lab contained 17 guided experiments, progressing from basic conditional evaluation to practical decision structures.

| Experiment | Concept investigated | Main discovery |
|---|---|---|
| 01 | Basic `if` | Python evaluates the value of a variable in a condition. |
| 02 | Boolean expressions | Comparisons can produce Boolean values independently of `if`. |
| 03 | Membership with `in` | Membership checks presence, not complete validity. |
| 04 | Direct Boolean conditions | Boolean variables can be evaluated directly. |
| 05 | Comparison expressions | Conditions can be expressed through comparisons. |
| 06 | `if` and `else` | `else` handles the alternative outcome. |
| 07 | `elif` | Additional conditions allow multiple decision branches. |
| 08 | Invalid values | An `else` branch can handle unrecognized input. |
| 09 | `and` | Both conditions must be satisfied. |
| 10 | `or` | At least one condition must be satisfied. |
| 11 | `not` | A condition's truth value can be reversed. |
| 12 | Combined logical conditions | Comparisons and negation can be combined. |
| 13 | Nested conditions | Later checks can depend on earlier decisions. |
| 14 | Agent tool selection | Tool existence must be established before checking availability. |
| 15 | Truthiness and falsiness | Ordinary values can be evaluated directly as conditions. |
| 16 | Truthiness with logical operators | Ordinary values can participate in combined conditions. |
| 17 | Practical conditional workflow | Multiple conditional concepts can represent a real decision process. |

## Important lessons from the experiments

### A successful condition is not necessarily a correct business decision

The priority-classification experiment demonstrated that Python can execute a branch successfully even when the programmer has failed to account for a particular input.

The code may run without errors while still implementing incomplete business logic.

### Indentation defines decision hierarchy

The nested-condition experiments demonstrated that indentation determines which conditions belong to which execution blocks.

This is especially important when representing dependent decisions.

### Existence and availability are different

The AI agent tool-selection experiment established that a tool can be registered within an agent's available tool definitions without necessarily being ready for execution.

Existence and availability represent different checks.

### Python truthiness is not business validation

A value can be truthy without being valid for a particular application.

For example, a negative item count is truthy, but a business rule may reject it.

---

# 8. Conditional Statements in Engineering

Conditional statements are not simply a Python learning topic. They are fundamental to implementing decision-making across engineering disciplines.

The following examples demonstrate how the concepts explored in this lab translate into the fields of engineering that the learning path targets.

## 8.1 AI Engineering

AI engineering involves integrating models, data, services and application logic into working systems.

Conditional statements are useful for determining what happens after a model produces an output.

For example, an AI-powered classification system may:

- Accept predictions above a confidence threshold.
- Request additional processing when confidence is insufficient.
- Reject outputs that fail validation.
- Route certain predictions for human review.

A simplified decision:

`if confidence >= confidence_threshold and not output_flagged:`

This combines a numerical comparison with a Boolean condition.

The conditional structure determines whether an output is accepted.

The important engineering lesson is that obtaining a model prediction is not the same as establishing that the prediction is suitable for downstream use.

## 8.2 AI Agent Engineering

Agent systems operate through a combination of model reasoning, tool discovery, execution and observation.

Conditional statements help control the agent's execution workflow.

For example:

- Does the requested tool exist?
- Is the tool currently available?
- Are the required arguments present?
- Did execution succeed?
- Does the returned result satisfy the agent's requirements?

A simplified decision:

`if tool_exists and tool_available:`

This checks two requirements before attempting execution.

A more detailed implementation may use nested conditions to distinguish between a missing tool and an unavailable tool.

This is particularly relevant to controlled tool execution, where an agent should not blindly attempt operations without first establishing that the necessary resources and permissions are available.

## 8.3 Machine Learning Engineering

Machine learning engineering involves building systems around model training, evaluation, inference and deployment.

Conditional statements can control decisions such as:

- Whether a model meets an evaluation threshold.
- Whether a prediction should be accepted.
- Whether a model requires retraining.
- Whether an inference request should be processed.
- Whether a model is eligible for deployment.

For example:

`if model_accuracy >= required_accuracy and model_test_passed:`

This represents a simplified model release requirement.

A production system would usually evaluate additional metrics and validation requirements, but the conditional structure provides the decision mechanism.

## 8.4 Systems Engineering

Systems engineering involves designing and managing interactions between components, services and processes.

Conditional statements are useful for expressing system states and determining how a system should respond.

Examples include:

- Determining whether a service is ready.
- Checking whether required components have initialized.
- Deciding whether a system should enter maintenance mode.
- Preventing an operation when a required dependency is unavailable.
- Determining whether a recovery procedure should execute.

A simplified condition:

`if service_ready and not maintenance_mode:`

This checks whether the service is ready and is not currently in maintenance mode.

The important connection is that conditional statements translate system requirements into executable decision rules.

## 8.5 Backend Engineering

Backend systems frequently evaluate requests before processing them.

Conditional statements can control:

- Authentication.
- Authorization.
- Input validation.
- Resource availability.
- Business rules.
- Transaction eligibility.
- API response decisions.

For example:

`if user_authenticated and user_has_permission:`

This checks whether a request satisfies two access requirements.

A real backend would need to distinguish authentication failures, authorization failures and other errors rather than treating every failure identically.

This is where nested conditions and carefully structured `elif` branches become useful.

## 8.6 Data Engineering

Data engineering involves collecting, transforming, validating and moving data through processing pipelines.

Conditional statements can determine how records should be handled.

Examples include:

- Rejecting incomplete records.
- Separating valid and invalid data.
- Identifying missing values.
- Routing records according to their classification.
- Applying different transformations based on record attributes.

A simplified condition:

`if record and record.get("customer_id"):`

This checks that a record exists and that it contains a truthy customer identifier.

The distinction between truthiness and validation remains important: a non-empty identifier is not automatically a valid identifier.

## 8.7 Automation Engineering

Automation systems execute tasks according to predefined rules and conditions.

Examples include:

- Sending notifications when an event occurs.
- Running a process when prerequisites are satisfied.
- Skipping operations when required resources are unavailable.
- Escalating tasks when deadlines are missed.
- Choosing different workflows according to task status.

A simplified condition:

`if task_ready and approval_received:`

This allows an automated task to proceed only when both requirements are satisfied.

## 8.8 Frontend and Design Engineering

Frontend systems use conditional logic to determine what users see and what interactions are available.

Examples include:

- Displaying loading indicators.
- Showing error messages.
- Revealing authenticated navigation.
- Disabling unavailable actions.
- Rendering different interface states.
- Displaying empty-state messages when a collection contains no items.

A simplified decision:

`if user_authenticated:`

The interface can render authenticated navigation; otherwise, it can present the sign-in experience.

In design engineering, this connects interface design to system behavior. An interface is not only a visual arrangement; it also communicates and responds to application states.

## 8.9 Information Systems Engineering

Information systems combine people, processes, data and software.

Conditional statements are useful for implementing organizational rules.

Examples include:

- Determining whether an employee can access a resource.
- Checking whether a transaction requires additional approval.
- Applying different workflows based on a request type.
- Determining whether a submitted application is eligible for processing.
- Escalating requests based on their status.

A simplified condition:

`if employee_authenticated and employee_authorized:`

This establishes two separate requirements for access.

The important point is that conditional logic allows organizational rules to become executable application behavior.

---

# 9. Independent Hands-On Challenge

## Project Deployment Eligibility Checker

The independent challenge was designed to test the ability to translate a practical engineering workflow into conditional statements without relying on AI-generated implementation code.

The task was to build a program that determines whether a project is eligible for deployment.

### Requirements

The program needed to:

1. Identify the project.
2. Represent the deployment environment.
3. Check whether project testing had passed.
4. Check whether security verification had passed.
5. Apply different deployment rules according to the environment.
6. Handle unrecognized deployment environments.
7. Produce meaningful explanations when deployment was blocked.

The challenge required the use of:

- `if`
- `elif`
- `else`
- Nested conditions
- Logical operators where appropriate
- Boolean variables

The challenge was intentionally independent: the implementation had to be written by the learner without AI-generated code.

---

# 10. Review of the Original Implementation

The original submission was:

```python
# ========================================================================================

# A PROJECT DEPLOYMENT ELIGIBILITY CHECKER USING CONDITIONAL STATEMENTS

# ========================================================================================

# Store project name
PROJECT_NAME = "Deploy.dev"
# Store project test results
TEST_DONE = True

# Deploment environments available
DEV_ENVIRONMENT = "development"
STAG_ENVIRONMENT = "staging"
PROD_ENVIRONMENT = "production"

# Store security approval status
SECURITY_VERIFIED = True

# First check wether project has passed testing
if TEST_DONE:
    print("Security status approval started...")

    # Secondly check if the project has received secrutiy approval
    if SECURITY_VERIFIED:
        print("Your project is ready for deployment.")

        # Check for the right deployment

        if ".dev" in PROJECT_NAME:
            print(f" Deploying {PROJECT_NAME} to {DEV_ENVIRONMENT}")

        elif ".stg" in PROJECT_NAME:
            print(f"Deploying {PROJECT_NAME} to {STAG_ENVIRONMENT}")

        elif ".prod" in PROJECT_NAME:
            print(f"Deploying {PROJECT_NAME} to {PROD_ENVIRONMENT}")

        else:
            print(
                f"{PROJECT_NAME} doesnt have a valid file extension.")

    else:
        print("Your project has failed the security verification.")

else:
    print("Finish all the project testing requirments before proceeding to the deployment phase.")

# authored by Eseru John Paul, an AI,and intelligent systems engineer in the making
```

## 10.1 What the original implementation got right

### A. It established a logical decision hierarchy

The program first checks testing, then security verification, and only proceeds to deployment selection if those requirements pass.

This is a sensible sequence.

### B. It used nested conditions appropriately

The security check is nested inside the testing condition.

Deployment selection is nested inside the security verification condition.

This means the program does not proceed to deployment selection if testing or security verification fails.

### C. It used `elif` to distinguish deployment targets

The program uses separate conditions to identify development, staging and production.

This demonstrates an understanding of multiple decision branches.

### D. It handled unrecognized project identifiers

The final `else` prevents an unrecognized suffix from being treated as a valid deployment target.

This is an important aspect of handling unexpected input.

### E. It used meaningful variable names

Names such as `PROJECT_NAME`, `TEST_DONE` and `SECURITY_VERIFIED` communicate the purpose of the stored values.

The use of uppercase names also follows the conventional Python naming style for constants.

## 10.2 What could be improved

### A. Deployment environment was inferred from the project name

The original program determined the deployment environment by checking whether the project name contained `.dev`, `.stg` or `.prod`.

However, the deployment environment and project name represent two different pieces of information.

A project named `Deploy.dev` could still be deployed to staging or production.

The environment should therefore be represented independently.

### B. Environment variables were defined but not used as decision inputs

The original program defined:

- `DEV_ENVIRONMENT`
- `STAG_ENVIRONMENT`
- `PROD_ENVIRONMENT`

However, these variables were only used in the output messages.

The program did not use them to establish which environment had been selected.

### C. Substring matching does not establish a genuine file extension

The expression:

`".dev" in PROJECT_NAME`

checks whether `.dev` appears anywhere in the project name.

It does not verify that `.dev` is actually the extension.

For the original challenge, this was a useful demonstration of membership testing, but a more precise implementation should use an explicit environment value or an appropriate extension-parsing method.

### D. The readiness message was premature

The program printed:

`Your project is ready for deployment.`

before confirming that a valid deployment target had been identified.

The project might have passed testing and security verification but still have an invalid deployment target.

A more precise message would distinguish between passing preliminary checks and being fully eligible for deployment.

### E. Production deployment had no additional approval requirement

The original implementation treated all three environments equally.

A more realistic workflow could require additional approval before production deployment.

This introduces environment-specific business rules.

### F. Failure reporting could be more informative

The original implementation handled testing failure and security failure separately, which was good.

However, a more developed implementation could also distinguish between multiple simultaneous failures and explain precisely which requirements remain unsatisfied.

---

# 11. Improved Implementation

File: `conditions_hands_on_improved.py`

The improved version retains the original implementation's overall approach while addressing its design limitations.

```python
# ========================================================================================
# PROJECT DEPLOYMENT ELIGIBILITY CHECKER
# IMPROVED VERSION OF THE ORIGINAL HANDS-ON CHALLENGE
# ========================================================================================

# CODE PURPOSE: Improve the original deployment eligibility checker by separating
# environment selection from project identification and introducing production approval.

# Store the project name.
PROJECT_NAME = "Deploy.dev"

# Store the project testing status.
TEST_DONE = True

# Store the security verification status.
SECURITY_VERIFIED = True

# Store the selected deployment environment.
DEPLOYMENT_ENVIRONMENT = "production"

# Store whether production deployment has received additional approval.
PRODUCTION_APPROVED = False


# First check whether the project has passed testing.
if TEST_DONE:

    # Confirm that project testing has been completed.
    print(f"{PROJECT_NAME} has passed project testing.")

    # Secondly check whether the project has passed security verification.
    if SECURITY_VERIFIED:

        # Confirm that security verification has passed.
        print(f"{PROJECT_NAME} has passed security verification.")

        # Check whether the selected deployment environment is development.
        if DEPLOYMENT_ENVIRONMENT == "development":

            # Proceed with development deployment.
            print(f"Deploying {PROJECT_NAME} to the development environment.")

        # Check whether the selected deployment environment is staging.
        elif DEPLOYMENT_ENVIRONMENT == "staging":

            # Proceed with staging deployment.
            print(f"Deploying {PROJECT_NAME} to the staging environment.")

        # Check whether the selected deployment environment is production.
        elif DEPLOYMENT_ENVIRONMENT == "production":

            # Check whether additional production approval has been received.
            if PRODUCTION_APPROVED:

                # Proceed with production deployment.
                print(f"Deploying {PROJECT_NAME} to the production environment.")

            # Handle production deployment without additional approval.
            else:

                # Explain why production deployment cannot proceed.
                print("Production deployment requires additional approval.")

        # Handle an unrecognized deployment environment.
        else:

            # Explain that the selected environment is invalid.
            print(f"Invalid deployment environment: {DEPLOYMENT_ENVIRONMENT}")

    # Handle failed security verification.
    else:

        # Explain why deployment cannot proceed.
        print(f"{PROJECT_NAME} has failed security verification. Deployment blocked.")

# Handle incomplete project testing.
else:

    # Explain why deployment cannot proceed.
    print("Complete all project testing requirements before deployment.")


# ========================================================================================
# AUTHOR: ESERU JOHN PAUL
# ========================================================================================
```

## 11.1 Improvements explained

### A. Independent environment selection

The improved version introduces:

`DEPLOYMENT_ENVIRONMENT = "production"`

The deployment environment is now independent of the project name.

This means the same project can be deployed to different environments without changing its identity.

### B. Exact environment comparisons

Instead of checking whether a suffix appears somewhere in a project name, the program compares the selected environment against recognized values.

This makes the environment decision more explicit.

### C. Additional production approval

Production deployment now requires a separate approval.

This demonstrates that different branches can have different business requirements.

### D. More precise messages

The improved version communicates testing, security and approval outcomes separately.

It also distinguishes an invalid environment from an environment that is valid but not yet approved.

### E. Preserved decision hierarchy

The original nested structure remains.

Testing is evaluated first, security second, and environment-specific decisions follow.

The improvement does not discard the original approach. It makes that approach more precise.

---

# 12. Expected Implementation

File: `conditions_hands_on_expected.py`

The expected implementation approaches the same problem from a slightly different design perspective.

Rather than immediately checking testing and security, it first establishes whether the selected deployment environment is recognized.

It then evaluates the project's eligibility requirements.

```python
# ========================================================================================
# PROJECT DEPLOYMENT ELIGIBILITY CHECKER
# EXPECTED SOLUTION
# ========================================================================================

# CODE PURPOSE: Evaluate project deployment eligibility using environment-specific rules
# and conditional statements.

# Store the project name.
PROJECT_NAME = "Deploy.dev"

# Store the selected deployment environment.
DEPLOYMENT_ENVIRONMENT = "production"

# Store whether project testing has passed.
TESTS_PASSED = True

# Store whether security verification has passed.
SECURITY_VERIFIED = True

# Store whether production deployment has received approval.
PRODUCTION_APPROVED = False


# Check whether the selected deployment environment is recognized.
if DEPLOYMENT_ENVIRONMENT == "development" or DEPLOYMENT_ENVIRONMENT == "staging" or DEPLOYMENT_ENVIRONMENT == "production":

    # Check whether the project has passed testing and security verification.
    if TESTS_PASSED and SECURITY_VERIFIED:

        # Handle development deployment.
        if DEPLOYMENT_ENVIRONMENT == "development":

            # Confirm that development deployment is permitted.
            print(f"{PROJECT_NAME} is eligible for development deployment.")

        # Handle staging deployment.
        elif DEPLOYMENT_ENVIRONMENT == "staging":

            # Confirm that staging deployment is permitted.
            print(f"{PROJECT_NAME} is eligible for staging deployment.")

        # Handle production deployment.
        elif DEPLOYMENT_ENVIRONMENT == "production":

            # Check whether production deployment has received additional approval.
            if PRODUCTION_APPROVED:

                # Confirm that production deployment is permitted.
                print(f"{PROJECT_NAME} is eligible for production deployment.")

            # Handle missing production approval.
            else:

                # Explain why production deployment is blocked.
                print("Production deployment blocked: additional approval required.")

    # Handle failed testing or security verification.
    else:

        # Identify which deployment requirements have not been satisfied.
        if not TESTS_PASSED and not SECURITY_VERIFIED:

            # Report both failed requirements.
            print("Deployment blocked: testing and security verification have not passed.")

        # Handle failed testing only.
        elif not TESTS_PASSED:

            # Report the failed testing requirement.
            print("Deployment blocked: project testing has not passed.")

        # Handle failed security verification only.
        elif not SECURITY_VERIFIED:

            # Report the failed security requirement.
            print("Deployment blocked: security verification has not passed.")

# Handle an unrecognized deployment environment.
else:

    # Report the invalid environment.
    print(f"Deployment blocked: '{DEPLOYMENT_ENVIRONMENT}' is not a recognized environment.")


# ========================================================================================
# AUTHOR: ESERU JOHN PAUL
# ========================================================================================
```

## 12.1 Understanding the expected implementation

### A. Environment validation happens first

The outer condition checks whether the selected environment is one of the three recognized environments.

The program does not evaluate deployment eligibility for an unrecognized environment.

This is a useful design pattern: validate an important input before proceeding with the operations that depend on it.

### B. Testing and security are combined

The expected implementation uses:

`if TESTS_PASSED and SECURITY_VERIFIED:`

Both requirements must be satisfied.

This expresses the deployment prerequisite directly through the `and` operator.

### C. Failure conditions are distinguished

If the combined condition fails, the program investigates which requirement failed.

It distinguishes:

- Both testing and security failed.
- Testing failed only.
- Security verification failed only.

This produces more informative output.

### D. Production approval remains environment-specific

The production branch introduces an additional nested approval check.

Development and staging do not require that additional approval in this example.

### E. Decision order is different

The improved implementation starts with testing.

The expected implementation starts with environment validation.

Both are valid approaches, but they prioritize different aspects of the workflow.

The expected version ensures that the target environment is recognized before evaluating deployment eligibility.

---

# 13. Comparing the Three Implementations

The three implementations solve the same general problem, but they demonstrate different levels of decision design.

| Design area | Original | Improved | Expected |
|---|---|---|---|
| Project identification | Yes | Yes | Yes |
| Environment selection | Inferred from name | Independent variable | Independent variable |
| Environment validation | Substring matching | Exact comparison | Explicit initial validation |
| Testing check | Yes | Yes | Yes |
| Security check | Yes | Yes | Yes |
| Combined logical conditions | No | No | Yes |
| Production approval | No | Yes | Yes |
| Detailed failure reporting | Limited | Moderate | More detailed |
| Nested conditions | Yes | Yes | Yes |
| Invalid environment handling | Yes | Yes | Yes |

## 13.1 What the original teaches

The original implementation demonstrates that the learner can translate a basic deployment workflow into conditional statements.

It has a sensible decision hierarchy and uses the major conditional structures correctly.

Its main limitations concern the design of the business rules, not an inability to use Python syntax.

## 13.2 What the improved version teaches

The improved implementation demonstrates how an existing solution can be refined without discarding its original structure.

It introduces better separation of information, more explicit environment selection and an additional production requirement.

It also demonstrates that a program can be improved by examining whether its variables and conditions accurately represent the intended system.

## 13.3 What the expected version teaches

The expected implementation demonstrates an alternative decision structure.

It introduces early environment validation, combines prerequisite checks using `and`, and distinguishes between different failure combinations.

It shows that multiple correct implementations can exist for the same requirements.

The quality of a solution is not determined only by whether it executes. It also depends on whether its structure represents the intended requirements clearly and correctly.

---

# 14. Important Engineering Lessons

This challenge demonstrates several principles that extend beyond Python syntax.

### 1. Separate information according to its responsibility

A project name and its deployment environment are different pieces of information.

Representing them independently makes the program more flexible.

### 2. Express business rules explicitly

If production requires additional approval, that requirement should exist as a separate condition.

It should not be hidden inside an unrelated condition or assumed to apply automatically.

### 3. Validate before proceeding

An invalid deployment environment should not be treated as a valid deployment target.

Input validation is an important part of reliable decision-making.

### 4. Make failure states distinguishable

A program should communicate why an operation cannot proceed.

Distinguishing between failed testing, failed security verification and missing production approval makes the system easier to understand and troubleshoot.

### 5. Understand the difference between syntax and logic

Python can execute a program successfully even when its business logic is incomplete.

Being able to write valid syntax is only one part of programming.

The deeper responsibility is to ensure that the conditions accurately represent the requirements.

### 6. There is rarely only one valid implementation

The improved and expected versions demonstrate different ways of organizing the same decisions.

The choice depends on the problem, the intended execution order, maintainability and the clarity of the resulting program.

---

# 15. Conclusion

This lab explored conditional statements as a fundamental mechanism for expressing decision-making in Python.

Starting with basic Boolean evaluation, the experiments progressed through comparison expressions, membership testing, conditional branches, logical operators, nested conditions and truthiness.

The independent deployment challenge then brought these concepts together in a practical engineering scenario.

The most important outcome is not simply knowing how to write `if`, `elif` and `else`.

It is understanding how to translate requirements into decisions, establish dependencies between conditions, account for unexpected inputs and design meaningful execution paths.

Conditional statements form part of the foundation for building intelligent applications, backend services, automated workflows, information systems and AI-powered systems.

They will continue to appear throughout the Python learning path, including future work involving functions, data structures, error handling, file processing, object-oriented programming and agent engineering.

**The objective is to move beyond writing conditions that work and develop the ability to design decision logic that correctly represents the system being built.**

---

**Lab status:** Fundamentals completed  
**Guided experiments:** 17  
**Independent challenge:** Completed and reviewed  
**Implementation versions:** Original, improved and expected  
**Next step:** Continue the progressive Python learning path.

