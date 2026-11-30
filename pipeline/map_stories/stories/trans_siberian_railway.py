"""Trans-Siberian Railway, 1891-1991 — map story builder (schema 3, expansion).
Sources: the Wikipedia articles Trans-Siberian Railway, Chinese Eastern Railway, Circum-Baikal Railway and
Amur Railway, read through `brief` and `research`.
Anchors: city points from P625 (the brief) and `places`. Reconstructed: every rail line is drawn through
named towns as a schematic polyline, not a surveyed track; the Amur, Mongolian and BAM waypoints, the
Moscow link, and the settlement and Manchurian-zone areas are conjectural."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

MOSCOW = (37.6175, 55.7506)
SAMARA = (50.101, 53.196)
UFA = (55.948, 54.726)
CHELYABINSK = (61.4, 55.15)
KURGAN = (65.34, 55.44)
PETROPAVL = (69.134, 54.867)
OMSK = (73.383, 54.967)
NOVOSIB = (82.917, 55.033)
KRASNOYARSK = (92.872, 56.009)
TAISHET = (98.02, 55.94)
IRKUTSK = (104.28, 52.289)
PORTBAIKAL = (104.8, 51.9)
LISTVYANKA = (104.86, 51.857)
SLYUD = (103.72, 51.657)
MYSOVAYA = (105.864, 51.716)
ULANUDE = (107.606, 51.827)
CHITA = (113.501, 52.033)
TARSKAYA = (114.497, 51.631)
MANZHOULI = (117.446, 49.591)
HAILAR = (119.7, 49.2)
HARBIN = (126.633, 45.75)
MUDANJIANG = (129.6, 44.55)
SUIFENHE = (131.15, 44.4)
USSURIYSK = (131.95, 43.8)
VLADIVOSTOK = (131.885, 43.115)
KHABAROVSK = (135.067, 48.483)
BLAGO = (127.534, 50.26)
CHANGCHUN = (125.32, 43.9)
PORTARTHUR = (121.25, 38.81)
BEIJING = (116.408, 39.904)
ULAANBAATAR = (106.906, 47.921)
NAUSHKI = (106.106, 50.392)
ERENHOT = (111.98, 43.65)
DATONG = (113.3, 40.1)
BRATSK = (101.633, 56.152)
SEVEROBAIK = (109.336, 55.636)
TYNDA = (124.7, 55.15)
KOMSOMOLSK = (137.0, 50.55)
SOVGAVAN = (140.28, 48.97)

W1 = [CHELYABINSK, KURGAN, PETROPAVL, OMSK, (78.0, 55.0), NOVOSIB]
W2 = [NOVOSIB, (87.5, 55.8), KRASNOYARSK, (95.5, 56.0), TAISHET, (101.0, 54.5), IRKUTSK]
BAIK = [IRKUTSK, PORTBAIKAL, SLYUD, MYSOVAYA, ULANUDE]
W3 = [ULANUDE, (110.0, 51.9), CHITA]
E1 = [VLADIVOSTOK, USSURIYSK, (132.8, 44.6), (133.7, 45.9), (134.7, 47.5), KHABAROVSK]
CER1 = [CHITA, TARSKAYA, MANZHOULI, HAILAR, (123.0, 47.5), HARBIN]
CER2 = [HARBIN, MUDANJIANG, SUIFENHE, USSURIYSK]
CER_S = [HARBIN, CHANGCHUN, (123.5, 41.5), PORTARTHUR]
A1 = [CHITA, (116.5, 52.9), (121.0, 53.5), (123.9, 54.0)]
# Magdagachi, Svobodny, Belogorsk (branch junction), Arkhara (about where Deya lies, 481 km short of
# Khabarovsk), Birobidzhan
BELOGORSK = (128.481, 50.88)
DEYA = (130.086, 49.422)
A2 = [(123.9, 54.0), (125.804, 53.451), (128.135, 51.377), BELOGORSK, DEYA, (132.912, 48.794), KHABAROVSK]
A2_W = A2[:5]   # Skovorodino to Deya, done by 1915
A2_E = A2[4:]   # Deya to Khabarovsk, 1915-1916
A_BR = [BELOGORSK, BLAGO]
# The source's "historically earliest configuration": Samara, Ufa, Chelyabinsk (Ryazan, Penza, Zlatoust waypoints)
EURO = [MOSCOW, (39.74, 54.63), (45.0, 53.2), SAMARA, UFA, (59.68, 55.17), CHELYABINSK]
MONG = [ULANUDE, NAUSHKI, ULAANBAATAR, ERENHOT, DATONG, BEIJING]
MANCH_BJ = [CHANGCHUN, (123.43, 41.8), (121.13, 41.1), (119.75, 40.0), BEIJING]
BAM = [TAISHET, BRATSK, SEVEROBAIK, TYNDA, KOMSOMOLSK, SOVGAVAN]
# The concession zone was a strip along the T-shaped line, not the whole triangle between its ends
CER_ZONE = merge_rings(hull(MANZHOULI, HAILAR, km=25), hull(HAILAR, (123.0, 47.5), km=25),
                       hull((123.0, 47.5), HARBIN, km=25), hull(HARBIN, MUDANJIANG, km=25),
                       hull(MUDANJIANG, SUIFENHE, km=25), hull(HARBIN, CHANGCHUN, km=25))

RU = ("Russian Empire", "Q34266")
SU = ("Soviet Union", "Q15180")
QING = ("Qing dynasty", "Q8733")


def rev(seg):
    return list(reversed(seg))


def build() -> dict:
    st = Story()

    def act(*ids):
        for i in ids:
            st.state(i, active=True)

    # 1
    st.step("rescript", "An imperial rescript", "March-May 1891",
            """On 9 March 1891 the Russian government announced by imperial rescript that a railway would be built across Siberia. Until then the country's vast east depended on rivers, which carried traffic for about five months a year, and on winter sledge roads. Proposals for Siberian lines had existed since the 1850s, but the state had long held back, and the design process took ten years. On 19 May the tsarevich Nicholas, the future Nicholas II, inaugurated the work at Vladivostok, while a second front opened at Chelyabinsk in the west.""",
            date=when(1891, 3, end=(1891, 5)), camera={"center": [95.0, 53.0], "zoom": 2.7},
            entities=[ent(*RU, role="announced the railway", show=True), ent("Vladivostok", "Q959", role="eastern start"),
                      ent("Chelyabinsk", "Q906", role="western start")])
    act("chelyabinsk", "vladivostok", "moscow")
    st.put("west", start=list(CHELYABINSK), at=list(CHELYABINSK))
    st.put("east", start=list(VLADIVOSTOK), at=list(VLADIVOSTOK))
    st.note(VLADIVOSTOK, "Nicholas opens the works, 19 May", "event")

    # 2
    st.step("west-east", "Two fronts, the Ob and the Ussuri", "1891-1901",
            """Work ran from both ends and, in time, on seven sections at once with about 62,000 workers. The first section, from Chelyabinsk to the Ob, was finished for about 900,000 pounds less than estimated. To save money and avoid disputes with landowners the line kept clear of existing towns, and as the Ob's banks near Tomsk were swampy it crossed the river about 70 km to the south, at Novonikolaevsk, today Novosibirsk; only a dead-end branch reached Tomsk, which lost its transit trade. In the east the track advanced from Vladivostok through Ussuriysk toward Khabarovsk, where a great Amur bridge slowed the work.""",
            date=when(1891, 6, end=(1901,)),
            entities=[ent(*RU, show=True), ent("Novosibirsk", "Q883", role="Ob crossing"), ent("Tomsk", "Q976", role="bypassed"),
                      ent("Omsk", "Q898"), ent("Khabarovsk", "Q4454"), ent("Ussuriysk", "Q196934")])
    act("omsk", "novosibirsk", "tomsk", "ussuriysk", "khabarovsk", "main", "ussuri")
    st.state("main", line=chain(W1))
    st.put("west", at=list(NOVOSIB), move="march", via=W1[1:-1])
    st.put("east", at=list(KHABAROVSK), move="march", via=E1[1:-1])
    conj(st)

    # 3
    st.step("baikal", "The gap at Lake Baikal", "1897-1904",
            """The western track pushed on through Krasnoyarsk to Irkutsk, but Lake Baikal, over 640 km long and more than 1,600 m deep, stopped it, and the line ended on either side of the lake. The ice-breaking train ferry Baikal, built in 1897 to Admiral Makarov's design in Newcastle, and the smaller Angara of about 1900 made the four-hour crossing between the two railheads. Both came in kit form to Listvyanka, where a shipyard was built to reassemble them. In winter sleighs crossed the ice. The Circum-Baikal line, finished in 1904, bypassed the ferries, which were kept in reserve until 1916.""",
            date=when(1897, end=(1904,)), camera={"center": [100.0, 54.5], "zoom": 4.2},
            entities=[ent(*RU, show=True), ent("Krasnoyarsk", "Q919"), ent("Irkutsk", "Q6576", role="Baikal railhead")])
    act("krasnoyarsk", "irkutsk", "listvyanka", "slyudyanka", "baikal-line")
    st.state("main", line=chain(W1, W2))
    st.state("baikal-line", line=chain(BAIK))
    st.hide("east")
    st.put("west", at=list(IRKUTSK), move="march", via=W2[1:-1])
    st.put("ferry", start=list(PORTBAIKAL), at=list(MYSOVAYA), move="sail")
    conj(st)
    st.note(LISTVYANKA, "Ferries Baikal and Angara", "label")

    # 4
    st.step("cer", "The Manchurian shortcut", "1897-1902",
            """East of Baikal, Russia chose to cut across northern Manchuria rather than follow the Amur. The finance minister Sergei Witte backed the Chinese Eastern Railway, a concession from the Qing government, built from 1897 to 1902 from Chita by Manzhouli and Harbin to Vladivostok, with a southern branch to Port Arthur. The shortcut drastically cut the distance, and the all-Russian Amur route was finished only a decade and more later. Harbin, where the branches met and the concession was run, grew into a major rail town.""",
            date=when(1897, 8, end=(1902,)), camera={"center": [118.0, 47.5], "zoom": 4.0},
            entities=[ent(*RU, show=True), ent(*QING, role="granted the concession", show=True), ent("Harbin", "Q42956", role="hub"),
                      ent("Chita", "Q53139")])
    act("chita", "ulanude", "harbin", "port-arthur", "manzhouli", "cer", "cer-s", "cer-zone")
    st.state("main", line=chain(W1, W2, BAIK, W3))
    st.state("cer", line=chain(CER1, CER2))
    st.state("cer-s", line=chain(CER_S))
    st.state("cer-zone", area=CER_ZONE)
    st.hide("ferry")
    st.put("west", at=list(CHITA), move="march", via=[ULANUDE])
    st.put("cer", start=list(CHITA), at=list(USSURIYSK), move="march", via=CER1[1:] + CER2[1:-1])
    conj(st)

    # 5
    st.step("war", "The test of the Russo-Japanese War", "1904-1905",
            """In the Russo-Japanese War the railway's importance and its limits both told, and they contributed to Russia's defeat. It was single-track, so trains had to wait in sidings for opposing trains to pass, and a troop or hospital train heading west held up the troops, supplies and ammunition heading east. Russia's forces stayed short of men and supplies, while Japan, with shorter lines of communication, could attack and advance. Military traffic also choked civilian freight. Historian Christian Wolmar adds that flimsy rails and rotting pine bridges made the line fragile, and that Japan knew it in 1904.""",
            date=when(1904, 2, end=(1905, 9)),
            entities=[ent(*RU, show=True), ent("Russo-Japanese War", "Q159950", role="the test"), ent(*QING)])
    st.hide("west"); st.hide("cer")
    st.put("troops", start=list(CHELYABINSK), at=list(PORTARTHUR), move="march", via=W1[1:] + W2[1:] + BAIK[1:] + W3[1:] + CER1[1:] + [CHANGCHUN])
    conj(st)
    st.note(PORTARTHUR, "Port Arthur, the southern terminus", "label")

    # 6
    st.step("settlers", "Four million settlers", "1906-1914",
            """The railway brought millions of peasants from the western provinces and Ukraine into Siberia; about four million arrived between 1906 and 1914, the peak years. Siberian grain had flowed west since about 1869, and in 1896 the government set the Chelyabinsk tariff-break to shield central Russian farming. The historian Christian Wolmar argues that settlement stayed thin: the land was too infertile, cold and distant, and little took root beyond about 48 km from the line. The belt drawn here is an impression of where the newcomers went.""",
            date=when(1906, end=(1914,)),
            entities=[ent(*RU, show=True), ent("Chelyabinsk", "Q906", role="tariff-break")])
    st.hide("troops")
    act("settle-belt")
    st.state("settle-belt", area=hull(CHELYABINSK, OMSK, NOVOSIB, KRASNOYARSK, km=80))
    st.put("settlers", start=list(CHELYABINSK), at=list(KRASNOYARSK), move="migrate", via=W1[1:] + [(87.5, 55.8)])
    conj(st)

    # 7
    st.step("amur", "The Amur line", "1907-1915",
            """Between 1907 and 1916 Russia laid the Amur Railway, the last section on its own soil, over 2,115 km long across Transbaikalia and the Amur region. It went up in four stages: Kuenga to Uryum in 1907-1911, Uryum to Kerak in 1909-1913, Kerak to Deya with a branch to Blagoveshchensk in 1911-1915, and Deya to Khabarovsk in 1915-1916. Around 54,000 workers were brought from central Russia and Siberia; the tsarist government forbade a foreign workforce. The waypoints drawn are schematic.""",
            date=when(1907, end=(1915,)), camera={"center": [123.0, 51.5], "zoom": 4.0},
            entities=[ent(*RU, show=True), ent("Khabarovsk", "Q4454", role="eastern end")])
    st.hide("settlers")
    act("amur-line", "blagoveshchensk", "amur-branch")
    st.state("amur-line", line=chain(A1, A2_W))
    st.state("amur-branch", line=chain(A_BR))
    st.put("amur", start=list(CHITA), at=list(DEYA), move="march", via=A1[1:] + A2_W[1:-1])
    conj(st)

    # 8
    st.step("complete", "Moscow to Vladivostok, 1916", "1916",
            """With the Deya-Khabarovsk stretch of the Amur line done in 1916, a continuous railway ran from Petrograd to Vladivostok north of the Chinese border, and since 1916 the Trans-Siberian has linked Moscow directly with Vladivostok. Today that track is 9,289 km long and spans eight time zones. Double track and electrification were still to come. The Moscow link drawn here is schematic and takes the earliest routing, by Samara, Ufa and Chelyabinsk; later trains also ran by Yaroslavl and Yekaterinburg.""",
            date=when(1916),
            entities=[ent(*RU, show=True), ent("Moscow", "Q649", role="western terminus"), ent("Samara", "Q894"), ent("Ufa", "Q911")])
    act("euro", "samara", "ufa")
    st.state("amur-line", line=chain(A1, A2))
    st.state("euro", line=chain(EURO))
    st.put("amur", at=list(KHABAROVSK), move="march", via=A2_E[1:-1])
    conj(st)

    # 9
    st.step("civil-war", "Legions and a civil war", "1918-1920",
            """After the revolution of 1917 the railway became the main line of communication of the Siberian Intervention. The Czechoslovak Legion, with armoured trains, held long stretches of the line and the allied troops who landed at Vladivostok backed Admiral Kolchak's White government in Omsk. Partisans blew up bridges and track, especially between Krasnoyarsk and Chita, and in the end the intervention failed. The legion rode east to Vladivostok, from where it left for home; Milan Stefanik travelled Moscow to Vladivostok in 1918.""",
            date=when(1918, end=(1920,)),
            entities=[ent("Czechoslovak Legions", "Q605324", role="held the line", show=True),
                      ent("Russian Civil War", "Q79911", role="the war")])
    st.hide("amur")
    st.put("legion", start=list(CHELYABINSK), at=list(VLADIVOSTOK), move="march", via=W1[1:] + W2[1:] + BAIK[1:] + W3[1:] + CER1[1:] + CER2[1:-1])
    st.note(OMSK, "Kolchak's government at Omsk", "event")
    st.note((99.5, 55.2), "Partisans cut track, Krasnoyarsk-Chita", "event")
    conj(st)

    # 10
    st.step("electric", "Electrification and double track", "1929-1939",
            """The line was re-engineered in the Soviet years. Electrification began in 1929, allowing train weights to double to about 6,000 tonnes, and was not completed until 2002; at the start people expected it to raise traffic by about 40 percent. By 1939 the whole length had been double-tracked, which answered the old limit of single-track working that had hurt in 1904. A heavy freight train heading west with Far Eastern cargo stands for the new capacity.""",
            date=when(1929, end=(1939,)),
            entities=[ent(*SU, show=True)])
    st.hide("legion")
    act("moscow")
    st.state("cer-zone", active=False)  # Russian control of the zone ended in the 1920s
    st.put("freight", start=list(VLADIVOSTOK), at=list(MOSCOW), move="trade", via=rev(E1)[1:] + rev(A2)[1:] + rev(A1)[1:] + rev(W3)[1:] + rev(BAIK)[1:] + rev(W2)[1:] + rev(W1)[1:] + rev(EURO)[1:-1])
    conj(st)

    # 11
    st.step("ww2-axis", "A link between Germany and Japan", "1939-1941",
            """While the Soviet-German pact held, the Trans-Siberian and its Trans-Manchurian branch were the essential link between Germany and Japan, as Germany's merchant shipping was shut down. Rubber was the main cargo, averaging about 300 tonnes a day by March 1941. Jews and anti-Nazis, the mathematician Kurt Godel among them, also used the line to escape Europe. Several thousand Jewish refugees made the trip on Curacao visas from the Dutch consul Jan Zwartendijk and Japanese visas from Chiune Sugihara in Kaunas, typically riding to Vladivostok and sailing on to the United States.""",
            date=when(1939, end=(1941, 6)),
            entities=[ent(*SU, show=True)])
    st.hide("freight")
    st.put("rubber", start=list(HARBIN), at=list(MOSCOW), move="trade", via=rev(CER1)[1:] + rev(W3)[1:] + rev(BAIK)[1:] + rev(W2)[1:] + rev(W1)[1:] + rev(EURO)[1:-1])
    st.put("refugees", start=list(MOSCOW), at=list(VLADIVOSTOK), move="march", via=EURO[1:] + W1[1:] + W2[1:] + BAIK[1:] + W3[1:] + A1[1:] + A2[1:] + rev(E1)[1:-1])
    conj(st)

    # 12
    st.step("ww2-war", "War and the Pacific route", "1941-1945",
            """After 22 June 1941 Germany's route to Japan was cut. The railway now served the Soviet Union: it was the end of the Pacific route that carried Lend-Lease goods from the United States, as much freight as the North Atlantic-Arctic and Iranian routes together, though limited to raw materials and non-military goods. It also moved industry from European Russia to Siberia and sent Far Eastern troops west in December 1941. In 1944-45 it served the concealed build-up of 90 divisions for the August 1945 offensive against Japan, though many crossed Siberia in their own vehicles to spare the line; in October 1944 Antonov and Stalin told Alanbrooke that only 26 of its 36 daily train pairs could be counted on for military traffic.""",
            date=when(1941, 6, end=(1945, 8)), camera={"center": [95.0, 53.0], "zoom": 2.7},
            entities=[ent(*SU, show=True)])
    st.hide("rubber"); st.hide("refugees")
    st.put("industry", start=list(MOSCOW), at=list(NOVOSIB), move="march", via=EURO[1:] + W1[1:-1])
    st.put("buildup", start=list(MOSCOW), at=list(CHITA), move="march", via=EURO[1:] + W1[1:] + W2[1:] + BAIK[1:] + W3[1:-1])
    conj(st)

    # 13
    st.step("bam", "Branches and the northern route", "1991",
            """By the end of the century the Trans-Siberian had grown into a system. The Trans-Manchurian line left the main track at Tarskaya and ran to Beijing by Harbin; the Trans-Mongolian left at Ulan-Ude for Ulaanbaatar and Beijing. In 1991 the Baikal-Amur Mainline, long delayed, was completed as a northern route, parting from the main line at Taishet, passing the north end of Lake Baikal, crossing the Amur at Komsomolsk-na-Amure and reaching the Tatar Strait at Sovetskaya Gavan. The branch positions beyond the sources' named stations are approximate.""",
            date=when(1991), camera={"center": [112.0, 51.0], "zoom": 3.0},
            entities=[ent("Baikal-Amur Mainline", "Q377967", role="northern route", show=False), ent("Mongolia", "Q711", role="Trans-Mongolian line"),
                      ent("Ulaanbaatar", "Q23430"), ent("Beijing", "Q956")])
    st.hide("industry"); st.hide("buildup")
    act("ulaanbaatar", "beijing", "mongol", "bam", "manch-bj")
    st.state("mongol", line=chain(MONG))
    st.state("bam", line=chain(BAM))
    st.put("bam-crew", start=list(TAISHET), at=list(SOVGAVAN), move="march", via=BAM[1:-1])
    conj(st)

    features = [
        city("moscow", MOSCOW, "Moscow", name="Moscow", qid="Q649", kind="city"),
        city("samara", SAMARA, "Samara", name="Samara", qid="Q894", kind="city"),
        city("ufa", UFA, "Ufa", name="Ufa", qid="Q911", kind="city"),
        city("chelyabinsk", CHELYABINSK, "Chelyabinsk", name="Chelyabinsk", qid="Q906", kind="city"),
        city("omsk", OMSK, "Omsk", name="Omsk", qid="Q898", kind="city"),
        city("novosibirsk", NOVOSIB, "Novosibirsk", name="Novosibirsk", qid="Q883", kind="city"),
        city("tomsk", (84.952, 56.489), "Tomsk", name="Tomsk", qid="Q976", kind="city"),
        city("krasnoyarsk", KRASNOYARSK, "Krasnoyarsk", name="Krasnoyarsk", qid="Q919", kind="city"),
        city("irkutsk", IRKUTSK, "Irkutsk", name="Irkutsk", qid="Q6576", kind="city"),
        city("listvyanka", LISTVYANKA, "Listvyanka", name="Listvyanka", kind="port"),
        city("slyudyanka", SLYUD, "Slyudyanka", name="Slyudyanka", kind="town"),
        city("ulanude", ULANUDE, "Ulan-Ude", name="Ulan-Ude", qid="Q6816", kind="city"),
        city("chita", CHITA, "Chita", name="Chita", qid="Q53139", kind="city"),
        city("manzhouli", MANZHOULI, "Manzhouli", name="Manzhouli", kind="town"),
        city("harbin", HARBIN, "Harbin", name="Harbin", qid="Q42956", kind="city"),
        city("port-arthur", PORTARTHUR, "Port Arthur", name="Port Arthur", kind="port"),
        city("khabarovsk", KHABAROVSK, "Khabarovsk", name="Khabarovsk", qid="Q4454", kind="city"),
        city("blagoveshchensk", BLAGO, "Blagoveshchensk", name="Blagoveshchensk", kind="city"),
        city("ussuriysk", USSURIYSK, "Ussuriysk", name="Ussuriysk", qid="Q196934", kind="city"),
        city("vladivostok", VLADIVOSTOK, "Vladivostok", name="Vladivostok", qid="Q959", kind="port"),
        city("ulaanbaatar", ULAANBAATAR, "Ulaanbaatar", name="Ulaanbaatar", qid="Q23430", kind="city"),
        city("beijing", BEIJING, "Beijing", name="Beijing", qid="Q956", kind="city"),
        march("main", "Trans-Siberian main line (schematic)", chain(W1, W2, BAIK, W3), route_kind="road"),
        march("ussuri", "Ussuri line, Vladivostok-Khabarovsk", chain(E1), route_kind="road"),
        march("baikal-line", "Circum-Baikal section", chain(BAIK), route_kind="road"),
        march("cer", "Chinese Eastern Railway", chain(CER1, CER2), route_kind="road"),
        march("cer-s", "Southern branch to Port Arthur", chain(CER_S), route_kind="road"),
        march("amur-line", "Amur Railway", chain(A1, A2), route_kind="road"),
        march("amur-branch", "Branch to Blagoveshchensk", chain(A_BR), route_kind="road"),
        march("euro", "Moscow link", chain(EURO), route_kind="road"),
        march("mongol", "Trans-Mongolian line", chain(MONG), route_kind="road"),
        march("manch-bj", "Trans-Manchurian line to Beijing", chain(MANCH_BJ), route_kind="road"),
        march("bam", "Baikal-Amur Mainline", chain(BAM), route_kind="road"),
        region("cer-zone", "influence", "Chinese Eastern Railway zone (approximate)", CER_ZONE, side="ru"),
        region("settle-belt", "spread", "Settlement belt along the line", hull(CHELYABINSK, OMSK, NOVOSIB, KRASNOYARSK, km=80), side="ru"),
    ]
    return st.doc(
        schema=3, slug="trans-siberian-railway", kind="expansion",
        entity={"name": "Trans-Siberian Railway", "wikidata": "Q58767"},
        title="The Trans-Siberian Railway, 1891-1991", date_label="1891-1991", year=1891,
        period={"start": {"year": 1891, "month": 3}, "end": {"year": 1991, "month": 12}},
        camera={"center": [95.0, 53.0], "zoom": 2.7},
        intro="""In 1891 the Russian government decided to bind its far-flung east to the heartland with a railway across Siberia. Work began at once at both ends, at Chelyabinsk and at Vladivostok, and ran for a quarter century before Moscow and the Pacific were joined on Russian ground in 1916. On the way the builders met a lake they could not cross, chose a Manchurian shortcut through Qing territory, and laid a last line along the Amur across permafrost. The railway carried settlers and soldiers, and its single track helped cost Russia a war with Japan; later it fed armies, refugees and cargo through a civil war and the Second World War. This replay follows the building and then the main uses and branches to 1991.""",
        outcome="""By 1916 a continuous line ran from Moscow to Vladivostok on Russian ground, today 9,289 km long; beside the older Manchurian shortcut it later gained a line through Mongolia to Beijing and a northern route, the Baikal-Amur Mainline.""",
        uncertainty="""All lines are schematic polylines through named stations, not surveyed track: the Moscow link, the Amur Railway waypoints, the Trans-Mongolian, Trans-Manchurian and Baikal-Amur routes, and the Circum-Baikal curve are reconstructed. The settlement belt and the Chinese Eastern Railway zone, drawn as a strip along the line, are rough outlines. The sources give construction dates only in broad spans, so step ranges are rounded; units are symbolic, not counts. Historians also disagree on whether the line was a success: Wolmar judges it a failure of planning, others stress the Manchurian section's economic and political weight.""",
        legend=[{"swatch": "#b91c1c", "label": "Railway line (schematic)", "style": "line"},
                {"swatch": "#2563eb", "label": "Area (approximate)", "style": "fill"}],
        sources=[{"title": "Trans-Siberian Railway - Wikipedia", "url": "https://en.wikipedia.org/wiki/Trans-Siberian_Railway", "kind": "web"},
                 {"title": "Chinese Eastern Railway - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chinese_Eastern_Railway", "kind": "web"},
                 {"title": "Amur Railway - Wikipedia", "url": "https://en.wikipedia.org/wiki/Amur_Railway", "kind": "web"}],
        sides=[{"id": "ru", "name": "Russian Empire", "color": "#b91c1c", "polity": {"name": RU[0], "wikidata": RU[1]}},
               {"id": "su", "name": "Soviet Union", "color": "#7c2d12", "polity": {"name": SU[0], "wikidata": SU[1]}},
               {"id": "cs", "name": "Czechoslovak Legion", "color": "#1d4ed8"}],
        units=[{"id": "west", "side": "ru", "kind": "group", "label": "Western builders"},
               {"id": "east", "side": "ru", "kind": "group", "label": "Eastern builders"},
               {"id": "ferry", "side": "ru", "kind": "ship", "label": "Ferry Baikal"},
               {"id": "cer", "side": "ru", "kind": "group", "label": "Manchurian builders"},
               {"id": "troops", "side": "ru", "kind": "army", "label": "Troop trains"},
               {"id": "settlers", "side": "ru", "kind": "group", "label": "Settlers"},
               {"id": "amur", "side": "ru", "kind": "group", "label": "Amur builders"},
               {"id": "legion", "side": "cs", "kind": "army", "label": "Czechoslovak Legion"},
               {"id": "freight", "side": "su", "kind": "caravan", "label": "Freight train"},
               {"id": "rubber", "side": "su", "kind": "caravan", "label": "Rubber to Germany"},
               {"id": "refugees", "side": "su", "kind": "group", "label": "Refugees"},
               {"id": "industry", "side": "su", "kind": "caravan", "label": "Evacuated industry"},
               {"id": "buildup", "side": "su", "kind": "army", "label": "1945 build-up"},
               {"id": "bam-crew", "side": "su", "kind": "group", "label": "BAM builders"}],
        features=features,
    )
