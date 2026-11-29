"""pipeline.triage.clean: deterministic Wikipedia-lead cleanup."""
from pipeline.triage.clean import clean_summary


def test_native_script_and_full_dates_become_years():
    s = "Qian Zhuangfei (Chinese: 钱壮飞; September 25, 1895 – April 1935) was a Chinese doctor and a secret agent."
    assert clean_summary("Qian Zhuangfei", s) == "Qian Zhuangfei (1895 – 1935) was a Chinese doctor and a secret agent."
    s = "Vong Savang (Lao: ເຈົ້າຟ້າ; 27 September 1931 – 2 May 1978) was the last Crown Prince of the Kingdom of Laos."
    assert clean_summary("Vong Savang", s) == "Vong Savang (1931 – 1978) was the last Crown Prince of the Kingdom of Laos."


def test_pronunciation_and_language_labels_go():
    s = "Teterow (German: [ˈteːtəʁoː] ) is a town of Germany, in the district of Rostock."
    assert clean_summary("Teterow", s) == "Teterow is a town of Germany, in the district of Rostock."
    s = "Valašské Klobouky (Czech pronunciation: [ˈvalaʃskɛː ˈkloboukɪ]; German: Wallachisch Klobouk) is a town in Zlín District."
    assert clean_summary("Valašské Klobouky", s) == "Valašské Klobouky is a town in Zlín District."
    s = "Doukas Gaitatzis (Greek: Δούκας Γαϊτατζής) also known as Kapetan Zervas (Greek: Καπετάν Ζέρβας) was a Greek chieftain."
    assert clean_summary("Doukas Gaitatzis", s) == "Doukas Gaitatzis also known as Kapetan Zervas was a Greek chieftain."


def test_born_and_circa_spans():
    s = "Ignatius Joseph III Younan (Syriac: ܐܓܢܛܝܘܣ; born 15 November 1944) is the Syriac Catholic Patriarch of Antioch."
    assert clean_summary("Ignatius Joseph III Younan", s) == "Ignatius Joseph III Younan (born 1944) is the Syriac Catholic Patriarch of Antioch."
    s = "Rogneda or Rogned (Church Slavonic: Рогънѣдь; c. 960 – c. 1000) is a person mentioned in the Primary Chronicle."
    assert clean_summary("Rogneda", s) == "Rogneda or Rogned (c. 960 – c. 1000) is a person mentioned in the Primary Chronicle."


def test_leaves_good_text_alone():
    assert clean_summary("Caleb Barnes Harman", "Caleb Barnes Harman (1772 – 3 January 1796) was an Anglo-Irish politician.") \
        == "Caleb Barnes Harman (1772 – 1796) was an Anglo-Irish politician."
    assert clean_summary("Mali Empire", "West African empire of the Mandinka.") is None
    assert clean_summary("Karayakupovo culture", "Karayakupovo culture was an archaeological culture in the Southern Urals.") is None
    assert clean_summary("Lirone", "The lirone (or lira da gamba) is the bass member of the lira family.") is None
    # a bracket after the first sentence is not touched
    s = "Teterow is a town. Its name (German: Teterow) is old."
    assert clean_summary("Teterow", s) is None


def test_years_survive_places_and_mixed_chunks():
    assert clean_summary("Bjørn Nørgaard", "Bjørn Nørgaard (born 21 May 1947 in Copenhagen) is a Danish artist.") \
        == "Bjørn Nørgaard (born 1947) is a Danish artist."
    assert clean_summary("Yu Chagwang", "Yu Chagwang (Korean: 유자광; Hanja: 柳子光, 1439 – June 15, 1512) was a Korean politician.") \
        == "Yu Chagwang (1439 – 1512) was a Korean politician."
    assert clean_summary("Giorgi Chitaia", "Giorgi Chitaia (Georgian: გიორგი ჩიტაია, November 10, 1890, Poti – August 24, 1986, Tbilisi) was a Georgian ethnographer.") \
        == "Giorgi Chitaia (1890 – 1986) was a Georgian ethnographer."
    assert clean_summary("Dorothy Wadham", "Dorothy Wadham ( WOD-əm; née Petre; 1534/1535 – 16 May 1618) was an English landowner.") \
        == "Dorothy Wadham (1534/1535 – 1618) was an English landowner."


def test_day_ranges_old_style_and_ad():
    assert clean_summary("Janusz III of Masovia", "Janusz III of Masovia (pl: Janusz III mazowiecki; ca. 27 September 1502 – 9/10 March 1526) was a Polish prince.") \
        == "Janusz III of Masovia (ca. 1502 – 1526) was a Polish prince."
    assert clean_summary("Boris Glinka", "Boris Glinka (Russian: Борис Глинка; 27 September [O.S. 14 September] 1914 – 11 May 1967) was a Soviet flying ace.") \
        == "Boris Glinka (1914 – 1967) was a Soviet flying ace."
    assert clean_summary("Demonax", "Demonax (Greek: Δημώναξ, Dēmōnax, gen.: Δημώνακτος; c. AD 70 – c. 170) was a Greek Cynic philosopher.") \
        == "Demonax (c. AD 70 – c. 170) was a Greek Cynic philosopher."
