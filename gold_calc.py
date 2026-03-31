def get_gold_input():
    """Get and validate gold amount input from user (Vori, Ana, Roti, Point)"""
    while True:
        try:
            print("\n" + "="*50)
            print("Enter gold amount (Format: Vori Ana Roti Point)")
            print("Example: 1 4 3 2 (for 1 Vori 4 Ana 3 Roti 2 Point)")
            print("="*50)
            print("Enter values (separated by space): ", end="")
            
            values = input().strip().split()
            
            if len(values) != 4:
                print("\n❌ Error: Please enter exactly 4 numbers!")
                continue
            
            vori = int(values[0])
            ana = int(values[1])
            roti = int(values[2])
            point = int(values[3])
            
            # Validate all inputs are non-negative
            if vori < 0 or ana < 0 or roti < 0 or point < 0:
                print("\n❌ Error: All values must be positive numbers!")
                continue
            
            # Validate Ana (0-15)
            if ana > 15:
                print("\n❌ Error: Ana cannot be more than 15!")
                continue
            
            # Validate Roti (0-5)
            if roti > 5:
                print("\n❌ Error: Roti cannot be more than 5!")
                continue
            
            # Validate Point (0-9)
            if point > 9:
                print("\n❌ Error: Point cannot be more than 9!")
                continue
            
            return vori, ana, roti, point
            
        except ValueError:
            print("\n❌ Error: Please enter valid numbers!")
        except KeyboardInterrupt:
            print("\n\n⚠️  Operation cancelled by user.")
            return None

def get_grams_input():
    """Get and validate gold amount in grams"""
    while True:
        try:
            print("\n" + "="*50)
            print("Enter gold weight in grams")
            print("="*50)
            print("Grams: ", end="")
            
            grams = float(input())
            
            if grams <= 0:
                print("\n❌ Error: Weight must be positive!")
                continue
                
            return grams
            
        except ValueError:
            print("\n❌ Error: Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\n⚠️  Operation cancelled by user.")
            return None

def convert_to_grams(vori, ana, roti, point):
    """
    Convert traditional units to grams
    1 Vori = 11.664 grams
    1 Ana = 1/16 Vori
    1 Roti = 1/96 Vori
    1 Point = 1/960 Vori
    """
    # Conversion factors
    VORI_TO_GRAM = 11.664
    ANA_TO_VORI = 1/16
    ROTI_TO_VORI = 1/96
    POINT_TO_VORI = 1/960
    
    # Calculate total in Vori
    total_vori = vori + (ana * ANA_TO_VORI) + (roti * ROTI_TO_VORI) + (point * POINT_TO_VORI)
    
    # Convert to grams
    total_grams = total_vori * VORI_TO_GRAM
    
    return round(total_grams, 3)

def convert_to_traditional(grams):
    """
    Convert grams to traditional units (Vori, Ana, Roti, Point)
    """
    VORI_TO_GRAM = 11.664
    
    # Convert grams to Vori
    total_vori = grams / VORI_TO_GRAM
    
    # Extract Vori
    vori = int(total_vori)
    remaining_vori = total_vori - vori
    
    # Convert remaining to Ana (1 Ana = 1/16 Vori)
    ana_decimal = remaining_vori * 16
    ana = int(ana_decimal)
    remaining_ana = ana_decimal - ana
    
    # Convert remaining to Roti (1 Roti = 1/96 Vori, which is 1/6 Ana)
    roti_decimal = remaining_ana * 6
    roti = int(roti_decimal)
    remaining_roti = roti_decimal - roti
    
    # Convert remaining to Point (1 Point = 1/960 Vori, which is 1/10 Roti)
    point = int(round(remaining_roti * 10))
    
    # Ensure point doesn't exceed 9
    if point >= 10:
        roti += 1
        point -= 10
    
    # Ensure roti doesn't exceed 5
    if roti >= 6:
        ana += 1
        roti -= 6
    
    # Ensure ana doesn't exceed 15
    if ana >= 16:
        vori += 1
        ana -= 16
    
    return vori, ana, roti, point

def get_price_per_gram():
    """Get and validate price per gram input"""
    while True:
        try:
            print("\n" + "="*50)
            print("💰 ENTER TODAY'S GOLD PRICE")
            print("="*50)
            print("Price per gram (BDT): ", end="")
            price = float(input())
            
            if price <= 0:
                print("\n❌ Error: Price must be positive!")
                continue
                
            return price
            
        except ValueError:
            print("\n❌ Error: Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\n⚠️  Operation cancelled by user.")
            return None

def calculate_prices(weight_grams, price_per_gram):
    """Calculate total price and after deductions"""
    total_price = weight_grams * price_per_gram
    price_after_10 = total_price * 0.90  # 10% deduction (100% - 10% = 90%)
    price_after_20 = total_price * 0.80  # 20% deduction (100% - 20% = 80%)
    
    return round(total_price, 2), round(price_after_10, 2), round(price_after_20, 2)

def display_results_traditional(vori, ana, roti, point, grams, price_per_gram, total_price, price_10, price_20):
    """Display results when input is in traditional units"""
    print("\n" + "="*60)
    print("                    GOLD CALCULATION RESULTS")
    print("="*60)
    print("\n📊 GOLD QUANTITY (Traditional Units):")
    print(f"   {vori} Vori, {ana} Ana, {roti} Roti, {point} Point")
    
    print("\n⚖️  WEIGHT CONVERSION:")
    print(f"   Total weight = {grams:.3f} grams")
    
    print("\n💰 PRICE CALCULATION:")
    print(f"   Price per gram = BDT {price_per_gram:,.2f}")
    print(f"   Total Price = BDT {total_price:,.2f}")
    
    print("\n💸 AFTER DEDUCTION:")
    print(f"   After 10% deduction = BDT {price_10:,.2f}")
    print(f"   After 20% deduction = BDT {price_20:,.2f}")
    
    print("\n" + "="*60)

def display_results_grams(grams, vori, ana, roti, point, price_per_gram, total_price, price_10, price_20):
    """Display results when input is in grams"""
    print("\n" + "="*60)
    print("                    GOLD CALCULATION RESULTS")
    print("="*60)
    print("\n⚖️  WEIGHT INPUT:")
    print(f"   {grams:.3f} grams")
    
    print("\n📊 EQUIVALENT IN TRADITIONAL UNITS:")
    print(f"   {vori} Vori, {ana} Ana, {roti} Roti, {point} Point")
    
    print("\n💰 PRICE CALCULATION:")
    print(f"   Price per gram = BDT {price_per_gram:,.2f}")
    print(f"   Total Price = BDT {total_price:,.2f}")
    
    print("\n💸 AFTER DEDUCTION:")
    print(f"   After 10% deduction = BDT {price_10:,.2f}")
    print(f"   After 20% deduction = BDT {price_20:,.2f}")
    
    print("\n" + "="*60)

def main():
    """Main program loop"""
    print("\n" + "="*60)
    print("         WELCOME TO GOLD CALCULATOR")
    print("     Bangladesh Units (Vori, Ana, Roti, Point)")
    print("="*60)
    
    while True:
        print("\n" + "─"*60)
        print("MAIN MENU:")
        print("1. Calculate from Traditional Units (Vori, Ana, Roti, Point)")
        print("2. Calculate from Grams")
        print("3. Exit")
        print("─"*60)
        
        try:
            choice = input("\nEnter your choice (1, 2, or 3): ").strip()
            
            if choice == "1":
                # Calculate from traditional units
                gold_input = get_gold_input()
                if not gold_input:
                    continue
                    
                vori, ana, roti, point = gold_input
                
                # Convert to grams
                grams = convert_to_grams(vori, ana, roti, point)
                
                # Get price per gram
                price_per_gram = get_price_per_gram()
                if not price_per_gram:
                    continue
                
                # Calculate prices
                total_price, price_10, price_20 = calculate_prices(grams, price_per_gram)
                
                # Display all results
                display_results_traditional(vori, ana, roti, point, grams, price_per_gram, 
                                          total_price, price_10, price_20)
                
            elif choice == "2":
                # Calculate from grams
                grams = get_grams_input()
                if not grams:
                    continue
                
                # Convert grams to traditional units
                vori, ana, roti, point = convert_to_traditional(grams)
                
                # Get price per gram
                price_per_gram = get_price_per_gram()
                if not price_per_gram:
                    continue
                
                # Calculate prices
                total_price, price_10, price_20 = calculate_prices(grams, price_per_gram)
                
                # Display all results
                display_results_grams(grams, vori, ana, roti, point, price_per_gram, 
                                    total_price, price_10, price_20)
                
            elif choice == "3":
                print("\n👋 Thank you for using Gold Calculator! Goodbye!")
                break
                
            else:
                print("\n❌ Error: Please enter 1, 2, or 3!")
                
            # Ask if user wants to continue
            print("\n" + "─"*60)
            print("Do you want to calculate another? (yes/no): ", end="")
            if input().strip().lower() != 'yes':
                print("\n👋 Thank you for using Gold Calculator! Goodbye!")
                break
                
        except KeyboardInterrupt:
            print("\n\n👋 Program terminated. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
