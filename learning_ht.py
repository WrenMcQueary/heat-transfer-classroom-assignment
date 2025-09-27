"""
Following the ht tutorial: https://ht.readthedocs.io/en/latest/tutorial.html
"""


from ht import nearest_material, k_material


if __name__ == "__main__":
    
    # Nearest material
    print(nearest_material("stone"))

    # Get properties of a material
    print(k_material("Stone, slate"))

    # 
