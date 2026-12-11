konsonanter = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "z"]

def hantera_gemen_och_versal(full_text:str, bokstavens_index:int, gemen:str) -> str:
    return gemen if full_text[bokstavens_index].islower() else gemen.upper()

def översätt_till_rövarspråk(input:str) -> str:
    gemen_input = input.lower()

    översättning = ""
    for i, bokstav in enumerate(gemen_input):
        översättning += hantera_gemen_och_versal(input, i, bokstav)

        if bokstav in konsonanter:
            översättning += "o" + bokstav

    return översättning

def översätt_från_rövarspråk(input:str) -> str:
    gemen_input = input.lower()

    översättning = ""
    hoppa_över = 0
    for i, bokstav in enumerate(gemen_input):
        if hoppa_över > 0:
            hoppa_över -= 1
            continue

        if bokstav not in konsonanter:
            översättning += hantera_gemen_och_versal(input, i, bokstav)
        else:
            if i < len(gemen_input) - 2:
                if gemen_input[i + 1] == "o" and gemen_input[i + 2] == bokstav:
                    översättning += input[i]
                    hoppa_över = 2
                    
    return översättning