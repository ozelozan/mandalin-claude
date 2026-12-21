"""PPTX'e tıklamayla görünme (soluklaşarak giriş) animasyonları ekler.
Nesne adı "k<N>_..." olan şekiller N. tıklamada birlikte görünür.
Kullanım: python3 animasyon.py sunum.pptx
"""
import re, sys, zipfile, shutil, os, tempfile


def zamanlama(gruplar, sp):
    sid = [3]

    def yeni():
        sid[0] += 1
        return sid[0]

    tiklar = []
    for n in sorted(gruplar):
        etkiler = []
        for j, spid in enumerate(gruplar[n]):
            tur = "clickEffect" if j == 0 else "withEffect"
            a, b, c = yeni(), yeni(), yeni()
            etkiler.append(
                f'<p:par><p:cTn id="{a}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="{tur}">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
                f'<p:to><p:strVal val="visible"/></p:to></p:set>'
                f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{c}" dur="400"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
                f'</p:childTnLst></p:cTn></p:par>')
        d1, d2 = yeni(), yeni()
        tiklar.append(
            f'<p:par><p:cTn id="{d1}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{d2}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            + "".join(etkiler) + '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = "".join(f'<p:bldP spid="{s}" grpId="0" animBg="1"/>' for n in sorted(gruplar) for s in gruplar[n] if s in sp)
    return ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
            + "".join(tiklar) +
            '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
            '</p:childTnLst></p:cTn></p:par></p:tnLst>' + (f'<p:bldLst>{bld}</p:bldLst>' if bld else '') + '</p:timing>')


def isle(dosya):
    tmp = tempfile.mktemp(suffix=".pptx")
    toplam = 0
    with zipfile.ZipFile(dosya) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.endswith("/"):  # klasör girdileri bulut paylaşımında sorun çıkarır
                continue
            veri = zin.read(item.filename)
            if re.match(r"ppt/slides/slide\d+\.xml$", item.filename):
                x = veri.decode("utf-8")
                gruplar, sp = {}, set()
                # her şekil: <p:sp> ya da <p:pic> içinde <p:cNvPr id=".." name="k3_...">
                for m in re.finditer(r'<p:(sp|pic|cxnSp)>.*?<p:cNvPr id="(\d+)" name="k(\d+)_[^"]*"', x, re.S):
                    tur, spid, n = m.group(1), m.group(2), int(m.group(3))
                    gruplar.setdefault(n, []).append(spid)
                    if tur == "sp":
                        sp.add(spid)
                if gruplar and "<p:timing>" not in x:
                    tm = zamanlama(gruplar, sp)
                    son = x.split("</p:cSld>")[-1]
                    if "<p:extLst>" in son:  # zamanlama extLst'ten önce gelmeli
                        i = x.rindex("<p:extLst>")
                        x = x[:i] + tm + x[i:]
                    else:
                        x = x.replace("</p:sld>", tm + "</p:sld>")
                    toplam += 1
                    veri = x.encode("utf-8")
            zout.writestr(item, veri)
    shutil.move(tmp, dosya)
    print("animasyon eklenen slayt:", toplam)


if __name__ == "__main__":
    isle(sys.argv[1])
