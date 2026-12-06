
def clean_my_list(some_list):
    ''' 
    Puhastab antud nimekirja elementide alguserst ja lõpust tühikud ning reavahetused. 

    Args:
    some_list (list: nimekiri, mis sisaldab puhastamata tekstielemente (nt faili read koos \n märgiga).
    Returns:
    list : Uus nimekiri, kus kõik elemendid on puhastatud.)
    '''

    clean_list = []

    for element in some_list:
        clean_element = element.strip()
        clean_list.append(clean_element)

    return clean_list


