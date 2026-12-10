#####################################################################################
#                                                                                   #
#    FILE: Lisker_Ethan_PostOffice                                                  #
#                                                                                   #
#    NAME: Ethan Lisker                                                             #
#                                                                                   #
#    DATE: 12/ /                                                                    #
#                                                                                   #
#    LOG: Version 1.0: 12/10/2026 - Finished main functions, input, and output      #
#                                                                                   # 
#    Bugs: None                                                                     #
#                                                                                   #
#    DESCRIPTION: Calculates postage cost for 5 pieces of mail based on their       #
#                 dimensions and the number of postal zones traveled.               #                                      
#                                                                                   #
#    CHALLENGES: Edgecases                                                          #
#####################################################################################

def get_size(length, height, width):
    """    
    Description: Determines the postage class of a piece of mail based on its 
                 dimensions (length, height, and thickness/width) in inches.
    Parameters:  length (float): The length of the mail piece in inches.
                 height (float): The height of the mail piece in inches.
                 width (float): The thickness of the mail piece in inches.
    Returns:     str: The mail class ("reg_post_card", "large_post_card", 
                 "envelope", "large_envelope", "package", "large_package", 
                 or "unmailable").
    """
    perimeter = length + 2 * height + 2 * width

    if 3.5 <= length <= 4.25 and 3.5 <= height <= 6 and 0.007 <= width <= 0.016:
        type = "reg_post_card"
    elif 4.25 < length < 6 and 6 < height < 11.5 and 0.007 <= width <= 0.015:
        type = "large_post_card"
    elif 3.5 <= length <= 6.125 and 5 <= height <= 11.5 and 0.016 < width < 0.25:
        type = "envelope"
    elif 6.125 < length < 24 and 11 <= height <= 18 and 0.25 <= width <= 0.5:
        type = "large_envelope"
    elif (length > 24 or height > 18 or width > 0.5) and perimeter <= 84:
        type = "package"
    elif (length > 24 or height > 18 or width > 0.5) and 84 < perimeter <= 130:                     
        type = "large_package"
    else:
        type = "unmailable"

    return type

def get_zone(zip_code):
    """
    Description: Converts a 5-digit zip code string into its corresponding 
                 postal zone (1 through 6).
    Parameters:  zip_code (str): A 5-digit zip code.
    Returns:     int: The postal zone number (1-6), or -1 if invalid.
    """
    zip_num = int(zip_code)

    if 1 <= zip_num <= 6999:
        return 1
    elif 7000 <= zip_num <= 19999:
        return 2
    elif 20000 <= zip_num <= 35999:
        return 3
    elif 36000 <= zip_num <= 62999:
        return 4
    elif 63000 <= zip_num <= 84999:
        return 5
    elif 85000 <= zip_num <= 99999:
        return 6
    else:
        return -1

def get_distance(zone1, zone2):
    """    
    Description: Calculates the number of postal zones a piece of mail 
                 must travel through between the starting and ending zones.
    Parameters:  zone1 (int): The postal zone of the starting zip code.
                 zone2 (int): The postal zone of the ending zip code.
    Returns:     int: The absolute difference between the two zones.
    """    
    total_distance = abs(zone1 - zone2)                                                             
    return total_distance

def get_cost(mail_type, distance):
    """
    Description: Calculates the total postage cost based on mail class and 
                 the number of zones traveled.
    Parameters:  mail_type (str): The postage class from get_size().
                 distance (int): The number of zones traveled from get_distance().
    Returns:     str: The formatted cost (e.g., ".23", "4.65") or "UNMAILABLE".
    """
    rates = {
        "reg_post_card": (0.20, 0.03),
        "large_post_card": (0.37, 0.03),
        "envelope": (0.37, 0.04),
        "large_envelope": (0.60, 0.05),
        "package": (2.95, 0.25),
        "large_package": (3.95, 0.35),
    }

    if mail_type not in rates:
        pass

    base_cost, per_zone = rates[mail_type]
    total = base_cost + (per_zone * distance)

    formatted = f"{total:.2f}"                                                  # Format to 2 decimal places; remove leading zero if under $1.00
    if total < 1:
        formatted = formatted.lstrip("0")

    return formatted

def main():
    """
    Description: Reads 5 lines of comma-separated mail data in a single run 
                 and prints the postage cost (or UNMAILABLE) after each line.
    Parameters:  None
    Returns:     None
    """
    print("Input 5 lines one by one. Each line must contain 3 numbers and two zip codes that represent, in order, the length, height, thickness, starting zip code and ending zip code of a piece of mail.")
    counter = 0
    while counter < 5:
        try:
            data = input().split(",")
            length = float(data[0].strip())
            height = float(data[1].strip())
            width = float(data[2].strip())
            zip1 = data[3].strip()
            zip2 = data[4].strip()
            counter += 1
        except:
            print("Invalid response.")
            continue
        
        mail_type = get_size(length, height, width)
        zone1 = get_zone(zip1)
        zone2 = get_zone(zip2)

        if mail_type == "unmailable" or zone1 == -1 or zone2 == -1:
            print("UNMAILABLE")
        else:
            distance = get_distance(zone1, zone2)
            print(get_cost(mail_type, distance))
    
main()