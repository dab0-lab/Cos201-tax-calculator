def calculate_tax():
    # 2009 U.S. Federal Tax Rates for different filing statuses
    # Format: list of (upper_limit, rate)
    brackets = [
        # 0: Single
        [(8350, 0.10), (33950, 0.15), (82250, 0.25), 
         (171550, 0.28), (372950, 0.33), (float('inf'), 0.35)],
        
        # 1: Married Filing Jointly or Qualifying Widow(er)
        [(16700, 0.10), (67900, 0.15), (137050, 0.25), 
         (208850, 0.28), (372950, 0.33), (float('inf'), 0.35)],
        
        # 2: Married Filing Separately
        [(8350, 0.10), (33950, 0.15), (68525, 0.25), 
         (104425, 0.28), (186475, 0.33), (float('inf'), 0.35)],
        
        # 3: Head of Household
        [(11950, 0.10), (45500, 0.15), (117450, 0.25), 
         (190200, 0.28), (372950, 0.33), (float('inf'), 0.35)]
    ]

    print("Filing Status:")
    print("0 - Single")
    print("1 - Married Filing Jointly or Qualifying Widow(er)")
    print("2 - Married Filing Separately")
    print("3 - Head of Household")

    while True:
        try:
            status = int(input("Enter your filing status (0-3): "))
            if 0 <= status <= 3:
                break
            print("Please enter a number between 0 and 3.")
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            income = float(input("Enter your taxable income: "))
            if income >= 0:
                break
            print("Income cannot be negative.")
        except ValueError:
            print("Please enter a valid number.")

    def compute_tax(income, bracket_list):
        tax = 0.0
        prev_limit = 0
        
        for upper, rate in bracket_list:
            if income <= prev_limit:
                break
                
            if upper == float('inf'):
                tax += (income - prev_limit) * rate
            elif income <= upper:
                tax += (income - prev_limit) * rate
                break
            else:
                tax += (upper - prev_limit) * rate
                prev_limit = upper
                
        return tax

    selected_brackets = brackets[status]
    total_tax = compute_tax(income, selected_brackets)

    print(f"\nYour 2009 federal income tax is: ${total_tax:,.2f}")


if __name__ == "__main__":
    calculate_tax()