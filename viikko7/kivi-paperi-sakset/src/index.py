import sys

from luo_peli import luo_peli


def main():
    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()

        peliolio = luo_peli(vastaus)

        if peliolio:
            print(
                "Peli loppuu kun pelaaja antaa virheellisen siirron eli jonkun muun kuin k, p tai s"
            )
            peliolio.pelaa()

        else:
            break


if __name__ == "__main__":
    if "--web" in sys.argv[1:]:
        from web import run_web_server

        run_web_server()
    else:
        main()
