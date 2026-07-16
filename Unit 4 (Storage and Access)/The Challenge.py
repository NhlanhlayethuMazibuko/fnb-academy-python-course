# The Smart ATM Withdrawal Simulator

# Bank balance
balance = 500

# Withdrawal
withdrawal = float(input("Withdrawal amount: "))

# Transaction
if withdrawal <= 0:
    print("Invalid amount. Withdraw more than R0.")

elif withdrawal <= balance:
    balance = balance - withdrawal
    print(f"Withdrawal successful! Remaining balance: R{balance}")
    
else:
    print("Declined. Insufficient funds.")