
# EXPERIMENT 01: Basic conditional execution

task_status = "ready"

if task_status == "ready":
 print("Executing task...")

 print("Task assessment complete.")


# EXPERIMENT 02: Observing Boolean evaluation

agent_status = "ready"

status_check = agent_status == "busy"

print(status_check)
print(type(status_check))


# EXPERIMENT 03: Checking whether incoming API data contains a required character.

# CODE PURPOSE: Investigate how Python's membership operator can produce a Boolean result when validating an API request.

# Store an email address received from an API request.
request_email = "@example.com"

# Check whether the email address contains the @ character.
email_is_valid = "@" in request_email

print(email_is_valid)  # Display the Boolean result of the check.
print(type(email_is_valid))  # Display the data type of the result.


# EXPERIMENT 04: Using an if statement to control frontend application behaviour.

# CODE PURPOSE: Demonstrate how a Boolean condition determines whether a particular instruction executes.

# Store whether the user has accepted the registration terms.
terms_accepted = True

if terms_accepted:  # Check whether the stored value is True.
# Display this message only when the condition is True.
 print("Registration can proceed.")

# Display this message regardless of the condition.
 print("Registration form submitted.")


# EXPERIMENT 05: Comparing direct Boolean values with comparison expressions.

# CODE PURPOSE: Investigate how an if statement evaluates different expressions to determine whether a code block should execute.

user_logged_in = True  # Store the user's authentication state.

if user_logged_in:  # Evaluate the Boolean value stored in the variable.
 print("Welcome back!")  # Display this message when the user is logged in.

account_balance = 50000  # Store the user's account balance.

# if account_balance > 0:  # Evaluate whether the account balance is greater than zero.
# Display this message when the comparison evaluates to True.
# print("Account has available funds.")


# EXPERIMENT 06: Using if and else to handle two possible outcomes.

# CODE PURPOSE: Demonstrate how an information system can execute different instructions depending on whether an access condition is True or False.

# Store whether the employee has permission to access the requested record.
employee_has_permission = True

# if employee_has_permission:  # Check whether the employee has permission.
# Execute this instruction when permission is True.
# print("Access granted.")
# else:  # Handle the alternative outcome when the if condition is False.
# Execute this instruction when permission is False.
# print("Access denied.")


# EXPERIMENT 07: Using elif to evaluate multiple possible conditions.

# CODE PURPOSE: Investigate how an automated workflow can classify incoming service requests according to their priority.

# Store the priority assigned to an incoming service request.
request_priority = "urgent"

# if request_priority == "high":  # Check whether the request has high priority.
# Execute when the priority is high.
# print("Escalate request immediately.")
# Check whether the request has medium priority if the first condition was False.
# elif request_priority == "medium":
# Execute when the priority is medium.
# print("Add request to the standard processing queue.")
# else:  # Handle all remaining priority values.
# Execute when neither preceding condition was True.
# print("Add request to the low-priority queue.")


# EXPERIMENT 08: Explicitly validating categories in a conditional chain.

# CODE PURPOSE: Investigate how an information system can distinguish valid request priorities from unrecognized input.

# Store the priority received from the request submission system.
request_priority = "urgent"

# if request_priority == "high":  # Check whether the submitted priority is high.
# print("Escalate request immediately.")  # Process high-priority requests.

# Check whether the submitted priority is medium.
# elif request_priority == "medium":
# Process medium-priority requests.
# print("Add request to the standard processing queue.")

# elif request_priority == "low":  # Check whether the submitted priority is low.
# Process low-priority requests.
# print("Add request to the low-priority queue.")

# else:  # Handle values that do not match any recognized priority.
# Reject unrecognized priority values.
# print("Invalid priority. Request requires validation.")

# EXPERIMENT 09: Combining conditions using the and logical operator.

# CODE PURPOSE: Investigate how an authentication system can require multiple conditions to be True before granting access.

account_is_active = True  # Store whether the user's account is active.

password_is_correct = True  # Store whether the submitted password is correct.

# Check whether both authentication requirements are satisfied.
# if account_is_active and password_is_correct:
# Execute when both conditions are True.
# print("Authentication successful. Access granted.")

# else:  # Handle situations where at least one authentication requirement is not satisfied.
# Execute when either or both conditions are False.
# print("Authentication failed. Access denied.")


# EXPERIMENT 10: Combining conditions using the or logical operator.

# CODE PURPOSE: Investigate how an automated alerting system can respond when at least one critical event occurs.

# Store whether the system has detected a critical error.
critical_error_detected = False

# Store whether the monitored service is unavailable.
service_unavailable = True

# Check whether at least one critical event has occurred.
# if critical_error_detected or service_unavailable:
# Trigger an alert when either condition is True.
# print("ALERT: Immediate investigation required.")

# else:  # Handle situations where neither critical event has occurred.
# print("System operating normally.")  # Display the normal status message.


# EXPERIMENT 11: Using the not logical operator to reverse a Boolean value.

# CODE PURPOSE: Investigate how an information system can use Boolean negation to control access to functionality during maintenance.

# Store whether the system is currently in maintenance mode.
maintenance_mode = False

# if not maintenance_mode:  # Check whether maintenance mode is inactive.
# Execute when maintenance_mode evaluates to False.
# print("Administrative functions are available.")

# else:  # Handle the alternative situation when maintenance mode is active.
# Execute when maintenance_mode evaluates to True.
# print("Administrative functions are temporarily unavailable.")


# EXPERIMENT 12: Combining comparison expressions with logical operators.

# CODE PURPOSE: Investigate how an ML inference service can evaluate multiple conditions before accepting a model prediction.

# Store the confidence score returned by the machine-learning model.
prediction_confidence = 0.92

# Store whether the prediction has been flagged for manual review.
prediction_flagged = True

# Require sufficient confidence and no review flag.
# if prediction_confidence >= 0.85 and not prediction_flagged:
# Execute when both requirements are satisfied.
# print("Prediction accepted automatically.")

# else:  # Handle predictions that fail at least one requirement.
# print("Prediction requires further review.")  # Request additional review.


# EXPERIMENT 13: Introducing nested conditional statements.

# CODE PURPOSE: Investigate how an information system can make a second access decision inside an existing conditional block.

# Store whether the employee has successfully authenticated.
employee_authenticated = False

# Store whether the employee has permission to access the requested resource.
employee_has_permission = True

# if employee_authenticated:  # Check whether the employee is authenticated.
# print("Authentication successful.")  # Confirm successful authentication.

# if employee_has_permission:  # Check permission only after authentication succeeds.
# Grant access when the employee has the required permission.
# print("Resource access granted.")

# else:  # Handle the situation where authentication succeeded but permission was not granted.
# Deny access because the employee lacks permission.
# print("Access denied: insufficient permissions.")

# else:  # Handle the situation where authentication itself failed.
# Deny access to an unauthenticated employee.
# print("Authentication failed.")


# EXPERIMENT 14: Using nested conditions for AI agent tool selection and execution.

# CODE PURPOSE: Investigate how an AI agent can check tool availability before attempting tool execution.

requested_tool = "web_search"  # Store the tool requested by the agent.

# Store whether the requested tool exists in the agent's registered tools.
tool_exists = True

# Store whether the requested tool is currently available for execution.
tool_available = False

if tool_exists:  # Check whether the requested tool exists.
 print("Requested tool found.")  # Confirm that the tool exists.

if tool_available:  # Check whether the existing tool is available.
# Proceed with tool execution when available.
 print("Executing requested tool.")

else:  # Handle an existing tool that is currently unavailable.
# Report the tool's availability problem.
 print("Tool exists but is currently unavailable.")

# else:  # Handle a requested tool that does not exist.
# Report that the agent cannot locate the tool.
# print("Requested tool was not found.")


# EXPERIMENT 15: Using truthiness to check whether a user has selected a theme.

# CODE PURPOSE: Investigate how Python evaluates a string directly as a condition.

# Store the user's preferred interface theme; an empty string means no selection was made.
preferred_theme = " "

if preferred_theme:  # Evaluate whether the preferred_theme string contains a truthy value.
# Apply the user's selected theme.
 print(f"Applying the {preferred_theme} theme.")

else:  # Handle the case where preferred_theme evaluates to False.
 print("Applying the default theme.")  # Use the system's default theme.


# EXPERIMENT 15B: Comparing the truthiness of different values.

# CODE PURPOSE: Observe how Python evaluates different ordinary values as conditions.

interface_items = ["Dashboard"]  # Store an empty list of interface items.

if interface_items:  # Evaluate the list directly as a condition.
 print("Interface items found.")  # Execute when the list is truthy.

else:  # Handle an empty or otherwise falsy list.
 print("No interface items found.")  # Execute when the list is falsy.


# EXPERIMENT 16: Combining truthiness with logical operators.

# CODE PURPOSE: Investigate how Python evaluates truthy and falsy values in combined conditions.

user_session = "active"  # Store the user's session status.

selected_workspace = "engineering"  # Store the workspace selected by the user.

# Check whether both values are truthy.
if user_session and selected_workspace:
# Proceed when both values are truthy.
 print("Opening the selected workspace.")

else:  # Handle a falsy value in either condition.
# Prevent access when either value is falsy.
 print("Cannot open the workspace.")


# EXPERIMENT 17: Combining conditional statements in a deployment workflow.

# CODE PURPOSE: Investigate how an application evaluates multiple conditions before approving a deployment.

deployment_status = "ready"  # Store the current deployment status.

security_check_passed = True  # Store whether the security assessment passed.

approval_received = False  # Store whether the deployment received approval.

if deployment_status == "ready":  # First check whether the deployment is ready.
    # Check security only after deployment readiness is confirmed.
    if security_check_passed:
        if approval_received:  # Check approval only after security passes.
            print("Deployment approved. Proceeding.")  # Allow the deployment.
        else:  # Handle a missing approval.
            print("Deployment requires approval.")  # Request approval.
    else:  # Handle a failed security assessment.
        # Prevent deployment.
        print("Deployment blocked: security check failed.")
else:  # Handle a deployment that is not ready.
    print("Deployment is not ready.")  # Prevent deployment.
