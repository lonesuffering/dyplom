"""Generate Google Docs batch JSONs for Chapters 3-4, Conclusion, Appendix A, and Lists (strict ZUT rules)."""

from __future__ import annotations

import json
from pathlib import Path

ops: list[dict] = []


def add_left_line(text: str, size: float = 11, bold: bool = False, italic: bool = False, space_above: float = 0, space_below: float = 4, font: str = "Times New Roman"):
    ops.append({
        "op": "append",
        "text": text,
        "font_family": font,
        "font_size": size,
        "bold": bold,
        "italic": italic,
        "alignment": "START",
        "space_above": space_above,
        "space_below": space_below,
    })


def add_unnumbered_chapter_title(title: str):
    """Used for Wprowadzenie, Wykaz ważniejszych oznaczeń i skrótów, Zakończenie, Bibliografia, Spisy (20 pt, bold)."""
    ops.append({
        "op": "heading",
        "text": title,
        "level": "1",
        "font_family": "Arial",
        "font_size": 20,
        "bold": True,
        "text_color": "#000000",
        "alignment": "START",
        "space_above": 36,
        "space_below": 24,
    })


def add_main_chapter_title(num: int, title: str):
    """ZUT Rule 2.1.3: 'ROZDZIAŁ X' (14 pt, bold) + Title below (20 pt, bold)."""
    ops.append({
        "op": "append",
        "text": f"ROZDZIAŁ {num}",
        "font_family": "Arial",
        "font_size": 14,
        "bold": True,
        "text_color": "#000000",
        "alignment": "START",
        "space_above": 42,
        "space_below": 12,
    })
    ops.append({
        "op": "heading",
        "text": f"{num}. {title}",
        "level": "1",
        "font_family": "Arial",
        "font_size": 20,
        "bold": True,
        "text_color": "#000000",
        "alignment": "START",
        "space_above": 4,
        "space_below": 28,
    })


def add_subchapter_title(num_str: str, title: str):
    """ZUT Rule 2.1.3: Poziom X.X. (np. 1.1.) - 17 pt, bold."""
    ops.append({
        "op": "heading",
        "text": f"{num_str} {title}",
        "level": "2",
        "font_family": "Arial",
        "font_size": 17,
        "bold": True,
        "text_color": "#000000",
        "alignment": "START",
        "space_above": 32,
        "space_below": 18,
    })


def add_subsubchapter_title(num_str: str, title: str):
    """ZUT Rule 2.1.3: Poziom X.X.X. (np. 1.2.1.) - 14 pt, bold."""
    ops.append({
        "op": "heading",
        "text": f"{num_str} {title}",
        "level": "3",
        "font_family": "Arial",
        "font_size": 14,
        "bold": True,
        "text_color": "#000000",
        "alignment": "START",
        "space_above": 22,
        "space_below": 14,
    })


def add_body_para(text: str, first_after_heading: bool = False):
    """ZUT Rule 2.1.3: Pierwszy akapit po tytule bez wcięcia; kolejne z wcięciem ~10 mm (28.3 pt)."""
    ops.append({
        "op": "append",
        "text": text,
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": False,
        "italic": False,
        "alignment": "JUSTIFIED",
        "indent_first_line": 0.0 if first_after_heading else 28.3,
        "space_above": 0,
        "space_below": 4,
    })


def add_equation(formula_str: str, eq_num: str):
    """ZUT Rule 2.1.4: Wyeksponowany wzór (12 pt) z numeracją po prawej stronie w nawiasach."""
    ops.append({
        "op": "rich-text",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "CENTER",
        "space_above": 10,
        "space_below": 10,
        "runs": [
            {"text": formula_str, "italic": True, "bold": False, "font_family": "Times New Roman", "font_size": 12},
            {"text": f"          ({eq_num})", "italic": False, "bold": False, "font_family": "Times New Roman", "font_size": 12},
        ],
    })


def add_bullet(bold_prefix: str, rest: str):
    ops.append({
        "op": "rich-text",
        "bullet_preset": "BULLET_DISC_CIRCLE_SQUARE",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "JUSTIFIED",
        "runs": [
            {"text": bold_prefix, "bold": True, "italic": False, "font_family": "Times New Roman", "font_size": 12},
            {"text": rest, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 12},
        ],
    })


def add_table_caption(num_str: str, title_no_dot: str, source_str: str):
    """ZUT Rule 2.1.6: Opis NAD tabelą: 'Tabela X.X.' (11 pt, bold) + opis (11 pt, bez kropki) + 'Źródło: ...' (11 pt)."""
    ops.append({
        "op": "rich-text",
        "font_family": "Times New Roman",
        "font_size": 11,
        "alignment": "START",
        "space_above": 16,
        "space_below": 2,
        "runs": [
            {"text": f"Tabela {num_str}. ", "bold": True, "italic": False, "font_family": "Times New Roman", "font_size": 11},
            {"text": title_no_dot, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 11},
        ],
    })
    ops.append({
        "op": "append",
        "text": f"Źródło: {source_str}",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": False,
        "italic": False,
        "alignment": "START",
        "space_above": 0,
        "space_below": 6,
    })


def add_code_listing(num: str, desc: str, code_lines: list[str], source: str = "Opracowanie własne"):
    """ZUT Rule 2.1.7: Opis NAD kodem (12 pt) + źródło (11 pt) + linie poziome + Courier New 11 pt."""
    ops.append({
        "op": "rich-text",
        "font_family": "Times New Roman",
        "font_size": 12,
        "alignment": "START",
        "space_above": 14,
        "space_below": 2,
        "runs": [
            {"text": f"Kod źródłowy {num} ", "bold": True, "italic": False, "font_family": "Times New Roman", "font_size": 12},
            {"text": desc, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 12},
        ],
    })
    ops.append({
        "op": "append",
        "text": f"Źródło: {source}",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": False,
        "italic": False,
        "alignment": "START",
        "space_above": 0,
        "space_below": 4,
    })
    ops.append({"op": "horizontal-rule"})
    for line in code_lines:
        ops.append({
            "op": "append",
            "text": line if line != "" else " ",
            "font_family": "Courier New",
            "font_size": 11,
            "bold": False,
            "italic": False,
            "alignment": "START",
            "indent_first_line": 0.0,
            "space_above": 0,
            "space_below": 0,
        })
    ops.append({"op": "horizontal-rule"})


def add_figure(tag: str, num: str, desc: str, source: str = "Opracowanie własne"):
    """ZUT Rule 2.1.5: Rysunek wyśrodkowany, opis POD rysunkiem: 'Rysunek X.X.' (11 pt, bold) + opis (11 pt, bez kropki) + Źródło."""
    ops.append({
        "op": "append",
        "text": f"{{{{{tag}}}}}",
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": False,
        "italic": False,
        "alignment": "CENTER",
        "space_above": 12,
        "space_below": 4,
    })
    ops.append({
        "op": "rich-text",
        "font_family": "Times New Roman",
        "font_size": 11,
        "alignment": "START",
        "space_above": 2,
        "space_below": 2,
        "runs": [
            {"text": f"Rysunek {num}. ", "bold": True, "italic": False, "font_family": "Times New Roman", "font_size": 11},
            {"text": desc, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 11},
        ],
    })
    ops.append({
        "op": "append",
        "text": f"Źródło: {source}",
        "font_family": "Times New Roman",
        "font_size": 11,
        "bold": False,
        "italic": False,
        "alignment": "START",
        "space_above": 0,
        "space_below": 10,
    })


# ==============================================================================
# ROZDZIAŁ 3. IMPLEMENTACJA SYSTEMU DETEKCJI LINII BRZEGOWEJ
# ==============================================================================
add_main_chapter_title(3, "Implementacja systemu detekcji linii brzegowej")

add_body_para(
    "Rozdział trzeci przedstawia realizację programistyczną opracowanego systemu detekcji linii brzegowej w języku Python. "
    "W podrozdziale 3.1 opisano warstwową architekturę projektu, potok wczytywania i pozyskiwania chmur punktów oraz mechanizm "
    "estymacji poziomu lustra wody i wielokryterialnej filtracji punktów brzegowych. Podrozdział 3.2 szczegółowo omawia "
    "implementację autorskiego algorytmu Adaptive Alpha-Shape, zastosowanych metod porównawczych oraz rozwiązania problemów "
    "numerycznych i topologicznych napotkanych podczas prac deweloperskich. W podrozdziale 3.3 zaprezentowano projekt oraz "
    "funkcjonalność aplikacji okienkowej wykonanej w bibliotece PyQt6.",
    first_after_heading=True,
)

add_subchapter_title("3.1.", "Potok wczytywania i filtracji chmur punktów")

add_body_para(
    "Kod źródłowy systemu zorganizowano w układzie warstwowym, rozdzielającym modele danych dziedzinowych, warstwę wejścia/wyjścia, "
    "algorytmy detekcji, moduł ewaluacji oraz warstwę prezentacji GUI. Pozwoliło to na utrzymanie wąskich interfejsów między "
    "komponentami oraz niezależne testowanie poszczególnych metod detekcji zarówno w trybie wsadowym (skrypt run_benchmark.py), "
    "jak i interaktywnym (run_gui.py). Zestawienie wszystkich modułów wraz z ich zakresem odpowiedzialności zawiera Tabela 3.1.",
    first_after_heading=True,
)

add_table_caption(
    "3.1",
    "Moduły opracowanego systemu i ich odpowiedzialność",
    "Opracowanie własne",
)

ops.append({
    "op": "insert-table",
    "table_data": [
        ["Moduł", "Plik źródłowy", "Zakres odpowiedzialności"],
        ["Domena", "src/domain/models.py", "Struktury danych PointCloudData, DetectionResult, MetricsResult oraz stałe klas ASPRS (LASClass)."],
        ["Wejście / Wyjście", "src/io/lidar_io.py", "Odczyt i zapis plików LAS/LAZ (laspy z backendem lazrs), estymacja Z_woda oraz obsługa GeoJSON/Shapefile (EPSG:2180)."],
        ["Dane syntetyczne", "src/data/synth_generator.py", "Generacja trzech wzorcowych zbiorów kontrolnych z ustalonym ziarnem 53867."],
        ["Dane GUGiK", "src/data/fetch_gugik.py", "Pobieranie kafli ISOK LAZ (2023) i wycinanie chmur wokół poligonów OT_PTWP_A z bazy BDOT10k (TERYT 3262)."],
        ["Algorytmy detekcji", "src/methods/*.py", "Implementacja metod: Convex Hull, Grid 2m, klasyczny Alpha-Shape, autorski Adaptive Alpha-Shape oraz narzędzia TIN."],
        ["Ewaluacja i wykresy", "src/evaluation/metrics.py, plotting.py", "Obliczanie metryk IoU, F1, d_H, RMSE, δ_A oraz generowanie zbiorczych plansz porównawczych 2×2."],
        ["Interfejs GUI", "src/gui/main_window.py", "Aplikacja okienkowa PyQt6 z osadzonym płótnem Matplotlib, tabelą metryk i eksportem GIS."],
    ],
    "table_header_bg_color": "#e8eef5",
    "table_header_text_color": "#000000",
    "table_header_bold": True,
    "table_font_family": "Times New Roman",
    "table_font_size": 9.5,
    "table_col_widths": [85, 130, 253],
    "table_border_color": "#999999",
    "table_border_width": 0.5,
})

add_body_para(
    "Warstwa danych rzeczywistych opiera się na skrypcie fetch_gugik.py, który wczytuje warstwę powierzchniowych obiektów "
    "wodnych OT_PTWP_A z powiatowego pakietu BDOT10k dla miasta Szczecin (kod TERYT 3262), pobiera odpowiadające im kafle "
    "chmur punktów ISOK z 2023 r. w formacie LAZ, a następnie przycina chmurę do bufora otaczającego poligon referencyjny "
    "i zapisuje wynik w układzie EPSG:2180. Skrypt udostępnia również opcje wiersza poleceń --list (wyświetlającą dostępne "
    "akweny z bazy BDOT10k) oraz --fetch-id, umożliwiającą automatyczne pobranie wybranego zbiornika.",
    first_after_heading=True,
)

add_body_para(
    "Po wczytaniu pliku LAS/LAZ przez funkcję read_point_cloud do obiektu PointCloudData pierwszym krokiem przetwarzania jest "
    "automatyczne oszacowanie rzędnej lustra wody Z_woda w funkcji estimate_water_level. Jeżeli w chmurze znajduje się co najmniej "
    "10 punktów klasy 9 (Woda), obliczana jest mediana ich wysokości; w przeciwnym razie algorytm wyznacza 2. percentyl wysokości "
    "punktów gruntu (klasa 2) lub całej chmury. Następnie funkcja filter_true_land_points aplikuje trójczłonowy warunek "
    "selekcji ze wzoru (2.2), zachowując wyłącznie punkty gruntu przewyższające taflę wody o co najmniej ΔZ_brzeg = 0,24 m "
    "i osiągające intensywność odbicia I ≥ 750. Rozwiązanie to przedstawiono na listingu (patrz Kod źródłowy 3.1).",
    first_after_heading=False,
)

add_code_listing(
    "3.1",
    "Estymacja rzędnej zwierciadła wody i filtracja punktów lądowych",
    [
        "def estimate_water_level(z: np.ndarray, classification: np.ndarray, intensity: np.ndarray) -> float:",
        "    water_mask = classification == LASClass.WATER",
        "    if np.sum(water_mask) >= 10:",
        "        return float(np.median(z[water_mask]))",
        "    ground_mask = classification == LASClass.GROUND",
        "    if np.sum(ground_mask) > 0:",
        "        return float(np.percentile(z[ground_mask], 2.0))",
        "    return float(np.percentile(z, 2.0))",
        "",
        "def filter_true_land_points(cloud: PointCloudData, delta_z_shore_m: float = 0.24, min_land_intensity: float = 750.0) -> np.ndarray:",
        "    water_z = (",
        "        cloud.water_level_z if cloud.water_level_z is not None",
        "        else estimate_water_level(cloud.z, cloud.classification, cloud.intensity)",
        "    )",
        "    is_ground = cloud.classification == LASClass.GROUND",
        "    above_water = cloud.z >= (water_z + delta_z_shore_m)",
        "    dry_reflectance = cloud.intensity >= min_land_intensity",
        "    return cloud.xy[is_ground & above_water & dry_reflectance]",
    ],
)

add_subchapter_title("3.2.", "Implementacja algorytmu Adaptive Alpha-Shape")

add_body_para(
    "Ze względu na konieczność przetwarzania setek tysięcy punktów w czasie poniżej jednej sekundy obliczenia geometryczne "
    "w pełni zwektoryzowano w bibliotece NumPy. Po wyznaczeniu dwuwymiarowej triangulacji Delaunaya (scipy.spatial.Delaunay) "
    "dla tablicy wierzchołków obliczane są długości boków oraz podwojone pole powierzchni każdego trójkąta za pomocą iloczynu "
    "wektorowego, co pozwala wyznaczyć promienie okręgów opisanych zgodnie ze wzorem (1.2) w jednej operacji macierzowej "
    "(patrz Kod źródłowy 3.2).",
    first_after_heading=True,
)

add_code_listing(
    "3.2",
    "Wektoryzowane wyznaczanie promieni okręgów opisanych",
    [
        "def compute_triangle_circumradii(points_xy: np.ndarray, simplices: np.ndarray) -> np.ndarray:",
        "    pts = points_xy[simplices]  # kształt: (N_tri, 3, 2)",
        "    a = np.linalg.norm(pts[:, 1] - pts[:, 0], axis=1)",
        "    b = np.linalg.norm(pts[:, 2] - pts[:, 1], axis=1)",
        "    c = np.linalg.norm(pts[:, 0] - pts[:, 2], axis=1)",
        "    double_area = np.abs(",
        "        (pts[:, 1, 0] - pts[:, 0, 0]) * (pts[:, 2, 1] - pts[:, 0, 1])",
        "        - (pts[:, 2, 0] - pts[:, 0, 0]) * (pts[:, 1, 1] - pts[:, 0, 1])",
        "    )",
        "    double_area = np.maximum(double_area, 1e-12)",
        "    return (a * b * c) / (2.0 * double_area)",
    ],
)

add_body_para(
    "W autorskim algorytmie Adaptive Alpha-Shape (moduł src/methods/adaptive_alpha_shape.py) dla przefiltrowanego zbioru "
    "punktów lądowych budowane jest drzewo cKDTree, z którego odczytywana jest odległość do k = 12 najbliższego sąsiada. "
    "Średnia wartość tego parametru w trzech wierzchołkach każdego trójkąta mnożona jest przez współczynnik alpha_scale = 1,65 "
    "i ograniczana do przedziału [α_min, α_max] = [2,0 m; 8,5 m]. Trójkąty o promieniu R(T) > α_local(T) przekazywane są do "
    "funkcji extract_cavity_polygon, która odrzuca artefakty brzegowe przy krawędzi kafla, scala trójkąty wodne operacją "
    "unary_union i naprawia ewentualne nieprawidłowości topologiczne funkcją shapely.make_valid. Następnie funkcja "
    "regularize_shoreline_polygon wygładza kontur buforem ±0,65 m, upraszcza go z tolerancją 0,22 m i zachowuje wyspy "
    "o polu co najmniej 40 m² (przy wyborze głównego akwenu spośród komponentów o powierzchni co najmniej 200 m²). Przebieg "
    "tej procedury ilustruje listing (patrz Kod źródłowy 3.3).",
    first_after_heading=False,
)

add_code_listing(
    "3.3",
    "Rdzeń autorskiego algorytmu Adaptive Alpha-Shape",
    [
        "tree = cKDTree(pts_xy)",
        "dists, _ = tree.query(pts_xy, k=k_neighbors + 1)",
        "local_spacing = dists[:, -1]",
        "",
        "tri = Delaunay(pts_xy)",
        "radii = compute_triangle_circumradii(pts_xy, tri.simplices)",
        "",
        "tri_spacing = np.mean(local_spacing[tri.simplices], axis=1)",
        "alpha_local = np.clip(alpha_scale * tri_spacing, alpha_min_m, alpha_max_m)",
        "",
        "raw_poly = extract_cavity_polygon(",
        "    pts_xy, tri.simplices, is_water_triangle=(radii > alpha_local), bounds=cloud.bounds,",
        ")",
        "final_poly = regularize_shoreline_polygon(raw_poly)",
    ],
)

add_body_para(
    "Dla celów porównawczych zaimplementowano trzy metody klasyczne o jednolitym interfejsie wywołania. Metoda Convex Hull "
    "(src/methods/convex_hull.py) wyznacza otoczkę wypukłą punktów klasy 9 lub głównej pustki pomiarowej po odrzuceniu klasy 9. "
    "Metoda rastrowa Grid 2m (src/methods/grid_contour.py) rzutuje punkty niebędące wodą na siatkę 2×2 m, stosuje domknięcie "
    "i otwarcie morfologiczne z elementem strukturalnym 2×2, a następnie identyfikuje największy spójny komponent pustki za "
    "pomocą funkcji scipy.ndimage.label i łączy jego komórki w poligon. Klasyczny algorytm Alpha-Shape (src/methods/alpha_shape.py) "
    "korzysta z tej samej funkcji extract_cavity_polygon, lecz z filtracją opartą wyłącznie na kodzie klasy i stałym globalnym "
    "progiem α = 3,0 m.",
    first_after_heading=False,
)

add_body_para(
    "W trakcie implementacji rozwiązano dwa istotne problemy techniczne. Pierwszym z nich były wyjątki biblioteki GEOS "
    "(TopologyException: side location conflict) pojawiające się przy łączeniu trójkątów stykających się pojedynczym wierzchołkiem "
    "na skomplikowanych liniach brzegowych z wyspą; problem wyeliminowano przez jawne wywołanie funkcji shapely.make_valid przed "
    "operacjami różnicy i buforowania. Drugim zagadnieniem była zgodność ze środowiskiem Python 3.9.6 w zakresie zapisu unii "
    "typów (Polygon | MultiPolygon), którą zapewniono poprzez dodanie dyrektywy from __future__ import annotations we wszystkich "
    "modułach pakietu src.",
    first_after_heading=False,
)

add_subchapter_title("3.3.", "Projekt i implementacja graficznego interfejsu użytkownika (GUI)")

add_body_para(
    "Graficzny interfejs użytkownika zrealizowano w module src/gui/main_window.py jako klasę ShorelineDetectionWindow dziedziczącą "
    "po QMainWindow z biblioteki PyQt6 [22]. Okno główne podzielono na lewy panel sterowania oraz prawy obszar analizy wyników. "
    "Panel sterowania umożliwia wybór gotowego zbioru danych z listy rozwijanej (presets) lub wskazanie dowolnego pliku LAS/LAZ "
    "i opcjonalnego poligonu referencyjnego BDOT10k, wybór trybu pracy (pojedyncza metoda lub równoczesne porównanie wszystkich "
    "czterech algorytmów) oraz modyfikację parametrów numerycznych, przy czym metoda _update_parameter_states dynamicznie "
    "aktywuje wyłącznie pola właściwe dla wybranej metody.",
    first_after_heading=True,
)

add_body_para(
    "Uruchomienie detekcji (metoda run_detection) wykonuje wybrane algorytmy synchronicznie i w razie podania poligonu "
    "referencyjnego oblicza metryki dokładności w module src/evaluation/metrics.py. Prawy obszar okna prezentuje wyniki na "
    "osadzonym płótnie biblioteki Matplotlib (pojedynczy wykres lub siatka porównawcza 2×2 z linią referencyjną) oraz w tabeli "
    "metryk ilościowych. Aplikacja udostępnia trzy przyciski eksportu: zapis wykrytej linii brzegowej do formatów wektorowych "
    "GeoJSON lub ESRI Shapefile w układzie EPSG:2180, zapis wizualizacji do pliku PNG oraz eksport tabeli metryk do pliku CSV. "
    "Wygląd działającej aplikacji przedstawiono w kolejnym rozdziale (patrz Rysunek 4.6 i Rysunek 4.7).",
    first_after_heading=False,
)

add_body_para(
    "Podsumowując, opracowana architektura systemu łączy przejrzysty podział na moduły z wysoką wydajnością wektorowych obliczeń "
    "NumPy i SciPy oraz pełną obsługą standardów geoprzestrzennych EPSG:2180. Przygotowane narzędzia wsadowe i aplikacja PyQt6 "
    "stanowią gotowe środowisko do przeprowadzenia szczegółowych eksperymentów porównawczych opisanych w rozdziale czwartym.",
    first_after_heading=False,
)
ops.append({"op": "horizontal-rule"})


# ==============================================================================
# ROZDZIAŁ 4. WYNIKI EKSPERYMENTÓW I DYSKUSJA
# ==============================================================================
add_main_chapter_title(4, "Wyniki eksperymentów i dyskusja")

add_body_para(
    "W niniejszym rozdziale przedstawiono wyniki eksperymentów porównawczych przeprowadzonych na trzech syntetycznych zbiorach "
    "kontrolnych oraz dwóch rzeczywistych zbiornikach wodnych zlokalizowanych na terenie Szczecina. Wszystkie obliczenia wykonano "
    "na komputerze MacBook Air z systemem macOS w środowisku Python 3.9.6 za pomocą skryptu run_benchmark.py, mierząc czas "
    "wykonania każdego algorytmu z wykorzystaniem zegara wysokiej rozdzielczości time.perf_counter. Podrozdział 4.1 analizuje "
    "zachowanie metod w kontrolowanych warunkach syntetycznych, podrozdział 4.2 weryfikuje skuteczność algorytmów na danych "
    "GUGiK ISOK i BDOT10k, natomiast podrozdział 4.3 omawia praktyczną użyteczność stworzonego interfejsu GUI.",
    first_after_heading=True,
)

add_subchapter_title("4.1.", "Wyniki testów na syntetycznych zbiorach kontrolnych")

add_body_para(
    "Pierwsza seria testów objęła zbiory Zbiornik_1_Regularny (prosty kontur o równomiernej gęstości punktów), "
    "Zbiornik_2_Nieregularny_Wyspa (głębokie zatoki oraz wyspa centralna) oraz Zbiornik_3_Roslinnosc_ZmiennaGestosc "
    "(pas szuwarów przybrzeżnych, nawisy koron drzew oraz czterokrotny spadek gęstości punktów na brzegu wschodnim). "
    "Zestawienie uzyskanych wartości metryk przedstawiono w tabeli (patrz Tabela 4.1), natomiast przebieg wyznaczonych "
    "granic na tle chmury punktów ilustrują wykresy porównawcze (patrz Rysunek 4.1, Rysunek 4.2 i Rysunek 4.3).",
    first_after_heading=True,
)

add_table_caption(
    "4.1",
    "Wyniki porównania czterech metod detekcji na syntetycznych zbiorach kontrolnych",
    "Opracowanie własne na podstawie pliku results/metrics_summary.csv",
)

ops.append({
    "op": "insert-table",
    "table_data": [
        ["Zbiór danych", "Metoda", "IoU", "F1", "RMSE [m]", "d_H [m]", "δ_A [%]", "Czas [ms]"],
        ["Zbiornik_1_Regularny", "Convex Hull (Baseline)", "0,9788", "0,9893", "0,83", "2,52", "+2,17", "152,1"],
        ["Zbiornik_1_Regularny", "Metoda rastrowa (Grid 2m)", "0,9783", "0,9890", "0,82", "2,47", "−1,54", "70,6"],
        ["Zbiornik_1_Regularny", "Klasyczny Alpha-Shape (α=3,0m)", "0,9875", "0,9937", "0,49", "1,71", "+1,27", "146,9"],
        ["Zbiornik_1_Regularny", "Autorski Adaptive Alpha-Shape", "0,9858", "0,9928", "0,54", "1,67", "+1,44", "227,9"],
        ["Zbiornik_2_Nieregularny_Wyspa", "Convex Hull (Baseline)", "0,7749", "0,8732", "20,12", "69,57", "+29,04", "208,5"],
        ["Zbiornik_2_Nieregularny_Wyspa", "Metoda rastrowa (Grid 2m)", "0,9689", "0,9842", "0,81", "2,39", "−2,21", "84,3"],
        ["Zbiornik_2_Nieregularny_Wyspa", "Klasyczny Alpha-Shape (α=3,0m)", "0,9816", "0,9907", "0,53", "1,88", "+1,88", "205,2"],
        ["Zbiornik_2_Nieregularny_Wyspa", "Autorski Adaptive Alpha-Shape", "0,9821", "0,9910", "0,50", "1,47", "+1,82", "304,1"],
        ["Zbiornik_3_Roslinnosc_ZmiennaGestosc", "Convex Hull (Baseline)", "0,8441", "0,9155", "5,58", "9,10", "−13,72", "122,3"],
        ["Zbiornik_3_Roslinnosc_ZmiennaGestosc", "Metoda rastrowa (Grid 2m)", "0,7835", "0,8786", "6,71", "11,61", "−21,63", "62,5"],
        ["Zbiornik_3_Roslinnosc_ZmiennaGestosc", "Klasyczny Alpha-Shape (α=3,0m)", "0,8269", "0,9053", "6,46", "22,24", "−14,60", "140,8"],
        ["Zbiornik_3_Roslinnosc_ZmiennaGestosc", "Autorski Adaptive Alpha-Shape", "0,9880", "0,9940", "0,46", "1,68", "+1,19", "149,4"],
    ],
    "table_header_bg_color": "#e8eef5",
    "table_header_text_color": "#000000",
    "table_header_bold": True,
    "table_font_family": "Times New Roman",
    "table_font_size": 9.0,
    "table_col_widths": [110, 108, 40, 40, 42, 42, 42, 44],
    "table_border_color": "#999999",
    "table_border_width": 0.5,
})

add_figure(
    "RYS_4_1",
    "4.1",
    "Porównanie wykrytych linii brzegowych dla zbioru Zbiornik_1_Regularny",
)

add_figure(
    "RYS_4_2",
    "4.2",
    "Porównanie wykrytych linii brzegowych dla zbioru Zbiornik_2_Nieregularny_Wyspa",
)

add_figure(
    "RYS_4_3",
    "4.3",
    "Porównanie wykrytych linii brzegowych dla zbioru Zbiornik_3_Roslinnosc_ZmiennaGestosc",
)

add_body_para(
    "Na najprostszym zbiorze Zbiornik_1_Regularny wszystkie cztery metody uzyskały wysoką zgodność z referencją (IoU powyżej 0,978). "
    "Nieznacznie wyższe IoU osiągnął klasyczny algorytm Alpha-Shape (0,9875 wobec 0,9858 dla metody autorskiej), co wynika z faktu, "
    "że na jednorodnej chmurze pozbawionej szuwarów wygładzanie morfologiczne buforem w metodzie adaptacyjnej delikatnie zaokrągla "
    "drobne nierówności konturu; mimo to odległość Hausdorffa d_H pozostała najniższa dla metody autorskiej (1,67 m).",
    first_after_heading=True,
)

add_body_para(
    "Zupełnie odmienny obraz wyłania się na zbiorze Zbiornik_2_Nieregularny_Wyspa. Otoczka wypukła (Convex Hull) zawiodła "
    "topologicznie, wypełniając wklęsłe zatoki i całkowicie pomijając wyspę, co przełożyło się na spadek IoU do 0,7749, "
    "zawyżenie powierzchni o +29,04% oraz maksymalny błąd d_H = 69,57 m. Zarówno klasyczny, jak i adaptacyjny Alpha-Shape "
    "poprawnie wyodrębniły wyspę i zatoki, przy czym metoda autorska osiągnęła najniższy błąd RMSE (0,50 m) oraz najniższą "
    "odległość Hausdorffa (1,47 m).",
    first_after_heading=False,
)

add_body_para(
    "Kluczową przewagę proponowanego rozwiązania uwidocznił zbiór Zbiornik_3_Roslinnosc_ZmiennaGestosc. Metody bazowe nie "
    "odróżniają trzcinowisk i koron drzew od suchego brzegu, zaniżając powierzchnię akwenu od −13,72% do −21,63% (Grid 2m). "
    "Co więcej, klasyczny Alpha-Shape ze stałym progiem α = 3,0 m uległ wyciekowi linii brzegowej w strefie rozrzedzonego "
    "skanowania na wschodnim brzegu, generując błąd Hausdorffa równy 22,24 m. Autorski Adaptive Alpha-Shape odfiltrował "
    "roślinność przybrzeżną i dostosował promień triangulacji do lokalnego zagęszczenia k-NN, osiągając IoU = 0,9880, "
    "RMSE = 0,46 m oraz d_H = 1,68 m.",
    first_after_heading=False,
)

add_subchapter_title("4.2.", "Ocena dokładności na rzeczywistych zbiornikach w Szczecinie (dane GUGiK)")

add_body_para(
    "Druga część eksperymentów objęła rzeczywiste chmury punktów ISOK z 2023 r. dla dwóch akwenów w Szczecinie: Jeziora "
    "Szmaragdowego (zbiornik śródleśny o stromych skarpach Puszczy Bukowej) oraz Stawu Brodowskiego (wydłużony zbiornik miejski "
    "z roślinnością przybrzeżną). Zbiorcze wyniki ilościowe umieszczono w tabeli (patrz Tabela 4.2), a wizualizacje konturów "
    "na tle klas punktów przedstawiono na wykresach (patrz Rysunek 4.4 i Rysunek 4.5).",
    first_after_heading=True,
)

add_table_caption(
    "4.2",
    "Wyniki porównania czterech metod detekcji na rzeczywistych danych GUGiK dla Szczecina",
    "Opracowanie własne na podstawie pliku results/metrics_summary.csv",
)

ops.append({
    "op": "insert-table",
    "table_data": [
        ["Zbiór danych", "Metoda", "IoU", "F1", "RMSE [m]", "d_H [m]", "δ_A [%]", "Czas [ms]"],
        ["GUGiK_1_Jezioro_Szmaragdowe", "Convex Hull (Baseline)", "0,8407", "0,9135", "8,81", "21,88", "−0,91", "281,9"],
        ["GUGiK_1_Jezioro_Szmaragdowe", "Metoda rastrowa (Grid 2m)", "0,7896", "0,8824", "8,84", "24,45", "−21,04", "95,8"],
        ["GUGiK_1_Jezioro_Szmaragdowe", "Klasyczny Alpha-Shape (α=3,0m)", "0,8291", "0,9066", "8,40", "35,28", "+0,26", "251,5"],
        ["GUGiK_1_Jezioro_Szmaragdowe", "Autorski Adaptive Alpha-Shape", "0,9186", "0,9575", "4,32", "16,35", "−3,82", "278,9"],
        ["GUGiK_2_Staw_Brodowski", "Convex Hull (Baseline)", "0,7804", "0,8766", "8,49", "27,95", "−15,59", "290,8"],
        ["GUGiK_2_Staw_Brodowski", "Metoda rastrowa (Grid 2m)", "0,6843", "0,8126", "9,23", "29,01", "−31,57", "31,0"],
        ["GUGiK_2_Staw_Brodowski", "Klasyczny Alpha-Shape (α=3,0m)", "0,7267", "0,8417", "8,78", "28,14", "−27,03", "300,8"],
        ["GUGiK_2_Staw_Brodowski", "Autorski Adaptive Alpha-Shape", "0,8734", "0,9324", "6,15", "26,38", "−11,40", "366,2"],
    ],
    "table_header_bg_color": "#e8eef5",
    "table_header_text_color": "#000000",
    "table_header_bold": True,
    "table_font_family": "Times New Roman",
    "table_font_size": 9.0,
    "table_col_widths": [110, 108, 40, 40, 42, 42, 42, 44],
    "table_border_color": "#999999",
    "table_border_width": 0.5,
})

add_figure(
    "RYS_4_4",
    "4.4",
    "Porównanie wykrytych linii brzegowych dla Jeziora Szmaragdowego w Szczecinie",
)

add_figure(
    "RYS_4_5",
    "4.5",
    "Porównanie wykrytych linii brzegowych dla Stawu Brodowskiego w Szczecinie",
)

add_body_para(
    "Na obu rzeczywistych zbiornikach autorski Adaptive Alpha-Shape wyraźnie przewyższył pozostałe metody pod względem "
    "wszystkich miar dokładności geometrycznej. Dla Jeziora Szmaragdowego uzyskano IoU = 0,9186 oraz zmniejszono błąd "
    "RMSE z 8,40–8,84 m do 4,32 m, jednocześnie ograniczając maksymalną odchyłkę Hausdorffa do 16,35 m (wobec 35,28 m "
    "dla klasycznego Alpha-Shape, który uległ wyciekowi na zalesionej skarpie). Na Stawie Brodowskim metoda autorska osiągnęła "
    "IoU = 0,8734 i RMSE = 6,15 m, podczas gdy metoda rastrowa Grid 2m utraciła ponad 31% powierzchni lustra wody (δ_A = −31,57%) "
    "wskutek obecności nawisów drzew i roślinności przybrzeżnej.",
    first_after_heading=True,
)

add_body_para(
    "Wyższe wartości błędów RMSE na danych rzeczywistych (4,32–6,15 m) w porównaniu ze zbiorami syntetycznymi wynikają "
    "z czterech obiektywnych czynników: 1) generalizacji geometrycznej referencyjnych poligonów BDOT10k odpowiadającej skali "
    "1:10 000, 2) różnicy czasowej między opracowaniem warstwy wektorowej BDOT10k a nalotem skaningu laserowego z 2023 r. "
    "(naturalne wahania poziomu wody i rozrost szuwarów), 3) silnego okapu drzew rzucającego cień laserowy na strome skarpy "
    "oraz 4) próbkowania chmury Jeziora Szmaragdowego z 3,02 mln do 500 tys. punktów podczas przygotowania zbioru testowego. "
    "Wszystkie cztery algorytmy zachowały bardzo krótki czas wykonania poniżej 0,4 s (od 31,0 ms do 366,2 ms). Zbiorcze "
    "zestawienie średnich wartości indeksu IoU we wszystkich pięciu eksperymentach przedstawia Tabela 4.3.",
    first_after_heading=False,
)

add_table_caption(
    "4.3",
    "Średnie wartości IoU dla wszystkich pięciu zbiorów danych",
    "Opracowanie własne na podstawie pliku results/metrics_summary.csv",
)

ops.append({
    "op": "insert-table",
    "table_data": [
        ["Metoda detekcji", "Średnia wartość IoU (5 zbiorów)"],
        ["Convex Hull (Baseline)", "0,8438"],
        ["Metoda rastrowa (Grid 2m)", "0,8409"],
        ["Klasyczny Alpha-Shape (α = 3,0 m)", "0,8704"],
        ["Autorski Adaptive Alpha-Shape", "0,9496"],
    ],
    "table_header_bg_color": "#e8eef5",
    "table_header_text_color": "#000000",
    "table_header_bold": True,
    "table_font_family": "Times New Roman",
    "table_font_size": 10.5,
    "table_col_widths": [260, 208],
    "table_border_color": "#999999",
    "table_border_width": 0.5,
})

add_subchapter_title("4.3.", "Analiza funkcjonalności opracowanego interfejsu GUI")

add_body_para(
    "Przeprowadzone testy użytkowe aplikacji PyQt6 potwierdziły przydatność zaprojektowanego interfejsu w praktycznych "
    "zadaniach weryfikacji i aktualizacji obiektów wodnych BDOT10k. Tryb pojedynczego detektora pozwala operatorowi na "
    "bezpośrednią regulację progów k-NN, współczynnika alpha_scale, przewyższenia ΔZ_brzeg oraz minimalnej intensywności "
    "I_min wraz z natychmiastowym podglądem wykrytego konturu na tle chmury punktów (patrz Rysunek 4.6). Z kolei tryb "
    "porównawczy generuje jednoczesny widok siatki 2×2 dla wszystkich czterech metod wraz z kompletną tabelą metryk ilościowych "
    "(patrz Rysunek 4.7), ułatwiając ocenę stabilności granicy przed wyeksportowaniem poligonu do pliku GeoJSON lub Shapefile "
    "w układzie EPSG:2180.",
    first_after_heading=True,
)

add_figure(
    "RYS_4_6",
    "4.6",
    "Okno aplikacji GUI w trybie pojedynczym dla metody Adaptive Alpha-Shape",
)

add_figure(
    "RYS_4_7",
    "4.7",
    "Okno aplikacji GUI w trybie porównawczym czterech metod detekcji",
)

add_body_para(
    "Podsumowując analizę wyników eksperymentalnych, autorski algorytm Adaptive Alpha-Shape osiągnął najwyższą średnią wartość "
    "IoU równą 0,9496 (wobec 0,8704 dla klasycznego Alpha-Shape i 0,8409 dla metody rastrowej), skutecznie rozwiązując problem "
    "szuwarów przybrzeżnych oraz wycieku granicy pod okapem leśnym przy zachowaniu czasu obliczeń rzędu 150–366 ms.",
    first_after_heading=False,
)
ops.append({"op": "horizontal-rule"})


# ==============================================================================
# ZAKOŃCZENIE (ZUT Rule 1.2: BEZ NUMERU ROZDZIAŁU, str. 9: 4 elementy)
# ==============================================================================
add_unnumbered_chapter_title("Zakończenie")

add_body_para(
    "W ramach niniejszej pracy dyplomowej zrealizowano wszystkie założenia określone w celu i zakresie badań. Zbudowano kompletny "
    "potok przetwarzania chmur punktów LiDAR w języku Python, zaimplementowano trzy metody porównawcze oraz autorski algorytm "
    "Adaptive Alpha-Shape, a także stworzono aplikację okienkową PyQt6 umożliwiającą wizualizację, ewaluację i eksport "
    "linii brzegowych do formatów GIS zgodnych z bazą BDOT10k.",
    first_after_heading=True,
)

add_body_para(
    "Uzyskane wyniki jednoznacznie odpowiadają na postawione pytania badawcze: na zbiorach o prostej geometrii i równomiernej "
    "gęstości skanowania metody klasyczne osiągają wysoką dokładność zbliżoną do algorytmu autorskiego (IoU ≈ 0,98–0,99), "
    "natomiast w warunkach obecności wysp, głębokich zatok, roślinności szuwarowej i silnego zadrzewienia brzegów jedynie "
    "proponowane podejście adaptacyjne zachowuje ciągłość i wierność konturu (średnie IoU = 0,9496 na pięciu badanych "
    "zbiorach, w tym 0,9186 na Jeziorze Szmaragdowym i 0,8734 na Stawie Brodowskim).",
    first_after_heading=False,
)

add_body_para(
    "Podczas realizacji projektu napotkano obiektywne trudności badawcze i inżynierskie. Najważniejszą z nich jest ograniczona "
    "szczegółowość referencyjnych poligonów BDOT10k (skala 1:10 000) oraz brak bezpośrednich, równoczesnych z nalotem LiDAR "
    "pomiarów terenowych GNSS wzdłuż brzegu, co wprowadza niepewność odniesienia na poziomie kilku metrów. Ponadto przetwarzanie "
    "dużych chmur punktów ISOK (rzędu kilku milionów odbić na obiekt) wymagało pełnej wektoryzacji obliczeń oraz rozwiązania "
    "problemów topologicznych geometrii GEOS w siatce trójkątów Delaunaya.",
    first_after_heading=False,
)

add_body_para(
    "Dalszy rozwój opracowanego systemu może obejmować rozszerzenie testów o kolejne akweny (m.in. Jezioro Rusałka w Szczecinie, "
    "dla którego przygotowano już dane w skrypcie pobierającym), weryfikację dokładności na podstawie terenowych pomiarów GNSS, "
    "normalizację radiometryczną intensywności sygnału laserowego względem kąta padania wiązki, automatyczny dobór parametrów "
    "filtracji, głębszą integrację z potokami PDAL oraz udostępnienie algorytmu w formie wtyczki do środowiska QGIS.",
    first_after_heading=False,
)
ops.append({"op": "horizontal-rule"})


# ==============================================================================
# DODATEK A (ZUT Rule 1.2: Dodatki numerowane literą A)
# ==============================================================================
add_unnumbered_chapter_title("Dodatek A. Instrukcja uruchomienia aplikacji i struktura repozytorium")

add_body_para(
    "Pełny kod źródłowy projektu, skrypty pobierające dane GUGiK oraz wyniki eksperymentów umieszczono w repozytorium GitHub "
    "pod adresem: https://github.com/lonesuffering/dyplom. Poniżej przedstawiono komendy wymagane do utworzenia środowiska "
    "wirtualnego Python, instalacji zależności, uruchomienia testów porównawczych, pobrania dodatkowych jezior z zasobu ISOK "
    "oraz otwarcia graficznego interfejsu użytkownika:",
    first_after_heading=True,
)

for cmd in [
    "python3 -m venv .venv",
    ".venv/bin/pip install -r requirements.txt",
    ".venv/bin/python run_benchmark.py",
    ".venv/bin/python run_gui.py",
    ".venv/bin/python src/data/fetch_gugik.py --list",
    ".venv/bin/python src/data/fetch_gugik.py --fetch-id <id>",
]:
    ops.append({
        "op": "append",
        "text": cmd,
        "font_family": "Courier New",
        "font_size": 11,
        "bold": False,
        "italic": False,
        "alignment": "START",
        "indent_first_line": 0.0,
        "space_above": 1,
        "space_below": 1,
    })

add_body_para(
    "Strukturę katalogów i głównych plików repozytorium przedstawiono poniżej:",
    first_after_heading=True,
)

tree_lines = [
    "dyplom/",
    "├── run_benchmark.py",
    "├── run_gui.py",
    "├── requirements.txt",
    "├── src/",
    "│   ├── data/          (synth_generator.py, fetch_gugik.py, gugik_helper.py)",
    "│   ├── domain/        (models.py)",
    "│   ├── evaluation/    (metrics.py, plotting.py)",
    "│   ├── gui/           (main_window.py)",
    "│   ├── io/            (lidar_io.py)",
    "│   └── methods/       (convex_hull.py, grid_contour.py, alpha_shape.py,",
    "│                       adaptive_alpha_shape.py, triangulation_utils.py)",
    "├── data/              (synthetic/, real/, raw/)",
    "├── results/           (metrics_summary.csv, metrics_summary.md, plots/, polygons/)",
    "└── thesis/            (build_ch3_ch4.py, praca_dyplomowa.md)",
]
for line in tree_lines:
    ops.append({
        "op": "append",
        "text": line,
        "font_family": "Courier New",
        "font_size": 11,
        "bold": False,
        "italic": False,
        "alignment": "START",
        "indent_first_line": 0.0,
        "space_above": 0,
        "space_below": 0,
    })
ops.append({"op": "horizontal-rule"})

out_dir = Path("/Users/note/uni/dyplom/thesis")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "batch_main.json").write_text(json.dumps(ops, ensure_ascii=False, indent=2), encoding="utf-8")
print("Generated thesis/batch_main.json with", len(ops), "operations.")


# ==============================================================================
# BATCH LISTS: SPIS TABEL, SPIS RYSUNKÓW, SPIS KODÓW ŹRÓDŁOWYCH (po Bibliografii)
# ==============================================================================
list_ops: list[dict] = []


def add_list_heading(title: str):
    list_ops.append({"op": "horizontal-rule"})
    list_ops.append({
        "op": "heading",
        "text": title,
        "level": "1",
        "font_family": "Arial",
        "font_size": 20,
        "bold": True,
        "text_color": "#000000",
        "alignment": "START",
        "space_above": 36,
        "space_below": 24,
    })


def add_list_entry(text: str):
    list_ops.append({
        "op": "append",
        "text": text,
        "font_family": "Times New Roman",
        "font_size": 12,
        "bold": False,
        "italic": False,
        "alignment": "START",
        "indent_first_line": 0.0,
        "space_above": 0,
        "space_below": 4,
    })


add_list_heading("Spis tabel")
for entry in [
    "Tabela 1.1. Klasyfikacja punktów w standardzie ASPRS LAS 1.4 istotna w procesie detekcji zbiorników wodnych",
    "Tabela 2.1. Charakterystyka syntetycznych i rzeczywistych zbiorów danych LiDAR wykorzystanych w badaniach",
    "Tabela 2.2. Zestawienie bibliotek języka Python wykorzystanych do budowy systemu detekcji i ewaluacji",
    "Tabela 3.1. Moduły opracowanego systemu i ich odpowiedzialność",
    "Tabela 4.1. Wyniki porównania czterech metod detekcji na syntetycznych zbiorach kontrolnych",
    "Tabela 4.2. Wyniki porównania czterech metod detekcji na rzeczywistych danych GUGiK dla Szczecina",
    "Tabela 4.3. Średnie wartości IoU dla wszystkich pięciu zbiorów danych",
]:
    add_list_entry(entry)

add_list_heading("Spis rysunków")
for entry in [
    "Rysunek 4.1. Porównanie wykrytych linii brzegowych dla zbioru Zbiornik_1_Regularny",
    "Rysunek 4.2. Porównanie wykrytych linii brzegowych dla zbioru Zbiornik_2_Nieregularny_Wyspa",
    "Rysunek 4.3. Porównanie wykrytych linii brzegowych dla zbioru Zbiornik_3_Roslinnosc_ZmiennaGestosc",
    "Rysunek 4.4. Porównanie wykrytych linii brzegowych dla Jeziora Szmaragdowego w Szczecinie",
    "Rysunek 4.5. Porównanie wykrytych linii brzegowych dla Stawu Brodowskiego w Szczecinie",
    "Rysunek 4.6. Okno aplikacji GUI w trybie pojedynczym dla metody Adaptive Alpha-Shape",
    "Rysunek 4.7. Okno aplikacji GUI w trybie porównawczym czterech metod detekcji",
]:
    add_list_entry(entry)

add_list_heading("Spis kodów źródłowych")
for entry in [
    "Kod źródłowy 3.1 Estymacja rzędnej zwierciadła wody i filtracja punktów lądowych",
    "Kod źródłowy 3.2 Wektoryzowane wyznaczanie promieni okręgów opisanych",
    "Kod źródłowy 3.3 Rdzeń autorskiego algorytmu Adaptive Alpha-Shape",
]:
    add_list_entry(entry)

(out_dir / "batch_lists.json").write_text(json.dumps(list_ops, ensure_ascii=False, indent=2), encoding="utf-8")
print("Generated thesis/batch_lists.json with", len(list_ops), "operations.")
