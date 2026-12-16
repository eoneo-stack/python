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
