
# CODE PURPOSE: Audit network devices, perform three checks per device, handle interruptions, and report inspection results.

# STORE THE NETWORK DEVICES.
network_data = {
    "network_devices": [
        {"name": "modem", "status": "online"},
        {"name": "gateway", "status": "online"},
        {"name": "hub", "status": "offline"},
        {"name": "repeater", "status": "online"},
        {"name": "bridge", "status": "offline"}
    ]
}

# CONTROL REPEATED AUDIT SESSIONS.
while True:

    # INITIALIZE THE AUDIT COUNTERS.
    devices_inspected = 0
    offline_devices = 0
    total_checks = 0
    successful_checks = 0
    failed_checks = 0

    # INITIALIZE THE AUDIT INTERRUPTION STATUS.
    audit_interrupted = False

    # DISPLAY THE AUDIT HEADER.
    print("\n========== NETWORK AUDIT STARTED ==========")

    # PROCESS EACH NETWORK DEVICE.
    for device in network_data["network_devices"]:

        # RETRIEVE THE CURRENT DEVICE'S INFORMATION.
        device_name = device["name"]
        device_status = device["status"]

        # DISPLAY THE CURRENT DEVICE.
        print(f"\nInspecting {device_name}...")

        # CHECK WHETHER THE DEVICE IS ONLINE.
        if device_status == "offline":

            # RECORD THE OFFLINE DEVICE.
            offline_devices += 1

            # REPORT THE FAILED INSPECTION.
            print(f"{device_name} is offline. Inspection failed.")

            # SKIP THE REMAINING CHECKS FOR THIS DEVICE.
            continue

        # RECORD THE SUCCESSFUL DEVICE INSPECTION.
        devices_inspected += 1

        # REPORT THE DEVICE'S ONLINE STATUS.
        print(f"{device_name} is online. Proceeding with checks.")

        # DEFINE THE THREE CHECKS TO PERFORM.
        device_checks = ["connectivity", "traffic", "signal"]

        # PERFORM EACH CHECK FOR THE CURRENT DEVICE.
        for check_name in device_checks:

            # REQUEST THE RESULT OF THE CURRENT CHECK.
            check_result = input(
                f"Enter {check_name} result for {device_name} (pass/fail/skip/critical): "
            ).lower()

            # HANDLE A CRITICAL CONDITION.
            if check_result == "critical":

                # RECORD THAT THE AUDIT WAS INTERRUPTED.
                audit_interrupted = True

                # REPORT THE CRITICAL CONDITION.
                print(f"Critical condition detected on {device_name}.")

                # TERMINATE THE ENTIRE DEVICE AUDIT.
                break

            # HANDLE A REQUEST TO SKIP THE REMAINING CHECKS.
            elif check_result == "skip":

                # REPORT THAT THE DEVICE CHECKS ARE BEING SKIPPED.
                print(f"Remaining checks for {device_name} skipped.")

                # SKIP THE REMAINING CHECKS FOR THIS DEVICE.
                continue

            # HANDLE A SUCCESSFUL CHECK.
            elif check_result == "pass":

                # RECORD THE SUCCESSFUL CHECK.
                successful_checks += 1

                # RECORD THAT A CHECK WAS PERFORMED.
                total_checks += 1

                # REPORT THE SUCCESSFUL CHECK.
                print(f"{check_name} check passed.")

            # HANDLE A FAILED CHECK.
            elif check_result == "fail":

                # RECORD THE FAILED CHECK.
                failed_checks += 1

                # RECORD THAT A CHECK WAS PERFORMED.
                total_checks += 1

                # REPORT THE FAILED CHECK.
                print(f"{check_name} check failed.")

            # HANDLE UNEXPECTED INPUT.
            else:

                # REPORT THAT THE INPUT WAS INVALID.
                print("Invalid input. Enter pass, fail, skip, or critical.")

                # REPEAT THE CURRENT CHECK.
                continue

        # CHECK WHETHER THE ENTIRE AUDIT WAS INTERRUPTED.
        if audit_interrupted:

            # TERMINATE THE OUTER DEVICE LOOP.
            break

        # REPORT COMPLETION OF THE CURRENT DEVICE.
        print(f"{device_name} inspection completed.")

    # EXECUTE THIS BLOCK IF THE OUTER LOOP COMPLETES WITHOUT BREAK.
    else:

        # REPORT NORMAL COMPLETION.
        print("\nAll devices have been processed.")

    # CALCULATE THE TOTAL NUMBER OF DEVICES.
    total_devices = devices_inspected + offline_devices

    # CALCULATE THE INSPECTION SUCCESS RATE.
    if total_devices > 0:
        inspection_success_rate = (devices_inspected / total_devices) * 100
    else:
        inspection_success_rate = 0

    # DISPLAY THE AUDIT REPORT.
    print("\n========== NETWORK AUDIT REPORT ==========")
    print(f"Total devices: {total_devices}")
    print(f"Devices successfully inspected: {devices_inspected}")
    print(f"Offline devices: {offline_devices}")
    print(f"Checks performed: {total_checks}")
    print(f"Successful checks: {successful_checks}")
    print(f"Failed checks: {failed_checks}")
    print(f"Inspection success rate: {inspection_success_rate:.1f}%")

    # REPORT THE FINAL AUDIT STATUS.
    if audit_interrupted:
        print("Audit status: Interrupted by critical condition.")
    else:
        print("Audit status: Completed normally.")

    # ASK WHETHER THE OPERATOR WANTS ANOTHER AUDIT.
    audit_choice = input("\nRun another audit? (yes/no): ").lower()

    # STOP THE MONITORING TOOL IF THE OPERATOR CHOOSES NO.
    if audit_choice != "yes":
        print("Network monitoring tool stopped.")
        break
