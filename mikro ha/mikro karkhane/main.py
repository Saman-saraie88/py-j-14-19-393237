





from tolid import tolid_mahsool
from foroosh import foroosh_mahsool
from anbar import barresi_mojoodi
from daramad import mohasebe_daramad
from hazine import mohasebe_hazine
from gozaresh import gozaresh_haftegi

tolid_kol = []
foroosh_kol = []

hazine_har_mahsool = 50
gheimat_foroosh = 80

while True:

    entekhab = input("1.tolid mahsool \n2.foroosh mahsool \n3.barresi mojoodi anbar \n4.mohasebe daramad \n5.mohasebe hazine tolid \n6.gozaresh haftegi \n7.khoroj \ngozine ra entekhab konid: ")

    mojoodi = sum(tolid_kol) - sum(foroosh_kol)

    match entekhab:
        case "1":
            tolid_mahsool(tolid_kol, hazine_har_mahsool)
        case "2":
            foroosh_mahsool(foroosh_kol, mojoodi, gheimat_foroosh)
        case "3":
            barresi_mojoodi(mojoodi)
        case "4":
            mohasebe_daramad(foroosh_kol, gheimat_foroosh)
        case "5":
            mohasebe_hazine(tolid_kol, hazine_har_mahsool)
        case "6":
            gozaresh_haftegi(hazine_har_mahsool, gheimat_foroosh)
        case _:
            break