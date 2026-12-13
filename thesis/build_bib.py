"""Generate Google Docs batch JSON for moving Bibliografia before Spis tabel."""

from __future__ import annotations

import json
from pathlib import Path

ops: list[dict] = [
    {
        "op": "heading",
        "text": "Bibliografia",
        "level": "1",
        "font_family": "Arial",
        "font_size": 20,
        "bold": True,
        "text_color": "#000000",
        "alignment": "START",
        "space_above": 36,
        "space_below": 24,
    }
]

bib_entries = [
    ("[1] American Society for Photogrammetry and Remote Sensing (ASPRS): ", "LAS Specification Version 1.4 – R15", ". ASPRS, Bethesda, 2019."),
    ("[2] Barber C. B., Dobkin D. P., Huhdanpaa H.: ", "The Quickhull algorithm for convex hulls", ". ACM Transactions on Mathematical Software, 22(4), str. 469–483, 1996."),
    ("[3] Brzank A., Heipke C., Goepfert J., Soergel U.: ", "Aspects of generating precise digital terrain models in the Wadden Sea from lidar – water classification and structure line extraction", ". ISPRS Journal of Photogrammetry and Remote Sensing, 63(5), str. 510–528, 2008."),
    ("[4] Butler H., Chambers B., Hartzell P., Glennie C.: ", "PDAL: The Point Data Abstraction Library", ". Computers & Geosciences, 148, art. 104680, 2021."),
    ("[5] Edelsbrunner H., Kirkpatrick D. G., Seidel R.: ", "On the shape of a set of points in the plane", ". IEEE Transactions on Information Theory, 29(4), str. 551–559, 1983."),
    ("[6] Edelsbrunner H., Mücke E. P.: ", "Three-dimensional alpha shapes", ". ACM Transactions on Graphics, 13(1), str. 43–72, 1994."),
    ("[7] Gillies S. i in.: ", "Shapely: manipulation and analysis of geometric objects in the Cartesian plane", ". Dokumentacja techniczna biblioteki Shapely 2.0, https://shapely.readthedocs.io, 2023."),
    ("[8] Główny Urząd Geodezji i Kartografii (GUGiK): ", "Standardy techniczne tworzenia i aktualizacji danych pomiarowych NMT oraz chmur punktów skaningu laserowego (ISOK)", ". GUGiK, Warszawa, https://www.geoportal.gov.pl, 2022."),
    ("[9] Gotlib D., Iwaniak A., Olszewski R.: ", "GIS. Obszary zastosowań", ". Wydawnictwo Naukowe PWN, Warszawa, 2007."),
    ("[10] Höfle B., Vetter M., Pfeifer N., Mandlburger G., Stötter J.: ", "Water surface mapping from airborne laser scanning using signal intensity and elevation data", ". Earth Surface Processes and Landforms, 34(12), str. 1635–1649, 2009."),
    ("[11] Jordahl K. i in.: ", "GeoPandas: Python tools for geographic data", ". Zenodo, https://geopandas.org, 2020."),
    ("[12] Kraus K., Pfeifer N.: ", "Determination of terrain models in wooded areas with airborne laser scanner data", ". ISPRS Journal of Photogrammetry and Remote Sensing, 53(4), str. 193–203, 1998."),
    ("[13] Kurczyński Z., Bakuła K.: ", "Generowanie referencyjnego numerycznego modelu terenu o zasięgu krajowym w oparciu o lotnicze skanowanie laserowe w projekcie ISOK", ". Archiwum Fotogrametrii, Kartografii i Teledetekcji, wydanie specjalne, str. 59–68, 2013."),
    ("[14] Mandlburger G., Pfennigbauer M., Pfeifer N.: ", "Analyzing near water surface penetration in laser bathymetry – A case study at the River Pielach", ". ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial Information Sciences, II-5/W2, str. 175–180, 2013."),
    ("[15] Montaigu T. i in.: ", "Laspy: Python library for reading, modifying and creating LAS/LAZ LiDAR files", ". Dokumentacja techniczna, https://laspy.readthedocs.io, 2024."),
    ("[16] Moreira A., Santos M. Y.: ", "Concave hull: A k-nearest neighbours approach for the computation of the region occupied by a set of points", ". Proceedings of the 2nd International Conference on Computer Graphics Theory and Applications (GRAPP), str. 61–68, Barcelona, 2007."),
    ("[17] Patejuk K., Pałka P.: ", "Zastosowanie uogólnionych α-kształtów do rekonstrukcji obrysów obiektów z chmur punktów LiDAR", ". Roczniki Geomatyki, 18(3), str. 45–56, 2020."),
    ("[18] Preparata F. P., Shamos M. I.: ", "Geometria obliczeniowa. Wprowadzenie", ". Wydawnictwa Naukowo-Techniczne, Warszawa, 2003."),
    ("[19] Rozporządzenie Ministra Rozwoju, Pracy i Technologii z dnia 27 lipca 2021 r.: ", "W sprawie bazy danych obiektów topograficznych oraz bazy danych obiektów ogólnogeograficznych, a także standardowych opracowań kartograficznych", ". Dziennik Ustaw 2021, poz. 1482, 2021."),
    ("[20] Shan J., Toth C. K. (red.): ", "Topographic Laser Ranging and Scanning: Principles and Processing", ". CRC Press, Boca Raton, 2018."),
    ("[21] Smeeckaert J., Mallet C., David N., Chehata N., Ferraz A.: ", "Large-scale classification of water areas using airborne topographic lidar data", ". Remote Sensing of Environment, 138, str. 134–148, 2013."),
    ("[22] Summerfield M.: ", "Rapid GUI Programming with Python and Qt", ". Prentice Hall, Upper Saddle River, 2015."),
    ("[23] Virtanen P. i in.: ", "SciPy 1.0: Fundamental algorithms for scientific computing in Python", ". Nature Methods, 17, str. 261–272, 2020."),
    ("[24] Vosselman G., Maas H.-G. (red.): ", "Airborne and Terrestrial Laser Scanning", ". Whittles Publishing, Dunbeath, 2010."),
    ("[25] Wehr A., Lohr U.: ", "Airborne laser scanning – an introduction and overview", ". ISPRS Journal of Photogrammetry and Remote Sensing, 54(2–3), str. 68–82, 1999."),
    ("[26] Xu S., Ye N., Xu S.: ", "A new method for shoreline extraction from airborne LiDAR point clouds", ". Remote Sensing Letters, 10(5), str. 496–505, 2019."),
]

for author_part, italic_title, rest_part in bib_entries:
    ops.append({
        "op": "rich-text",
        "font_family": "Times New Roman",
        "font_size": 11,
        "alignment": "JUSTIFIED",
        "space_below": 4,
        "runs": [
            {"text": author_part, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 11},
            {"text": italic_title, "bold": False, "italic": True, "font_family": "Times New Roman", "font_size": 11},
            {"text": rest_part, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 11},
        ],
    })

ops.append({"op": "horizontal-rule"})

out_path = Path("/Users/note/uni/dyplom/thesis/batch_bib.json")
out_path.write_text(json.dumps(ops, ensure_ascii=False, indent=2), encoding="utf-8")
print("Generated", out_path, "with", len(ops), "operations.")
