"""Funciones y configuración compartidas por todos los cuadernos."""
from pathlib import Path
import cv2, numpy as np, matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parents[1]
DATA, FIG = RAIZ / 'data', RAIZ / 'figuras'

LADO = 512
CANAL = 'b'
KERNEL = 7
NIVEL = 'baja'
NIVELES = {'baja': (20, 0.10, 5, 0.05, 0.05), 'media': (45, 0.20, 10, 0.08, 0.10), 'alta': (80, 0.35, 15, 0.10, 0.15)}


def leer(ruta, lado=None):
    """Lee una imagen en BGR; si se da `lado`, reduce su lado mayor a ese tamaño."""
    img = cv2.imread(str(ruta))
    if lado:
        escala = lado / max(img.shape[:2])
        if escala < 1:
            img = cv2.resize(img, None, fx=escala, fy=escala, interpolation=cv2.INTER_AREA)
    return img


def canal(img, nombre=CANAL):
    """Devuelve el canal gris, H o S (HSV), a o b (Lab)."""
    if nombre == 'gris':
        return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    espacio, i = {'H': (cv2.COLOR_BGR2HSV, 0), 'S': (cv2.COLOR_BGR2HSV, 1),
                  'a': (cv2.COLOR_BGR2LAB, 1), 'b': (cv2.COLOR_BGR2LAB, 2)}[nombre]
    return cv2.cvtColor(img, espacio)[..., i]


def otsu(x):
    """Umbral de Otsu; si el fondo (filas del borde) queda blanco, se invierte para que la fruta sea blanca."""
    _, m = cv2.threshold(x, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return 255 - m if m[[0, -1]].mean() > 127 else m


def preprocesar(img):
    """ADR-05: sin corrección de luz ni filtro de ruido."""
    return img


def mostrar(imgs, titulos, archivo=None, columnas=None):
    """Muestra imágenes lado a lado (original + transformaciones) y guarda la figura."""
    columnas = columnas or len(imgs)
    filas = int(np.ceil(len(imgs) / columnas))
    fig, ax = plt.subplots(filas, columnas, figsize=(3 * columnas, 3.2 * filas), squeeze=False)
    for a in ax.flat:
        a.axis('off')
    for a, im, t in zip(ax.flat, imgs, titulos):
        a.imshow(cv2.cvtColor(im, cv2.COLOR_BGR2RGB) if im.ndim == 3 else im, cmap='gray')
        a.set_title(t, fontsize=9)
    plt.tight_layout()
    if archivo:
        plt.savefig(FIG / archivo, dpi=200)
    plt.show()


def dice_iou(pred, real):
    """Dice e IoU entre una máscara predicha y la anotada."""
    p, r = pred > 0, real > 0
    inter, union = (p & r).sum(), (p | r).sum()
    return 2 * inter / (p.sum() + r.sum()), inter / union


def estandarizar(img, lado=LADO):
    """Rellena con negro una imagen ya reducida hasta un cuadrado lado×lado."""
    h, w = img.shape[:2]
    return cv2.copyMakeBorder(img, (lado - h) // 2, lado - h - (lado - h) // 2,
                              (lado - w) // 2, lado - w - (lado - w) // 2, cv2.BORDER_CONSTANT)


def mascara_canny(img, t1, t2):
    """Bordes de Canny engrosados y con sus contornos externos rellenos."""
    bordes = cv2.dilate(cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), t1, t2), np.ones((3, 3), np.uint8))
    contornos, _ = cv2.findContours(bordes, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return cv2.drawContours(np.zeros_like(bordes), contornos, -1, 255, cv2.FILLED)


def segmentar(img, k=KERNEL, metodo='componentes', canny=None):
    """ADR-06: máscara inicial, apertura + cierre, regiones y cajas de las regiones mayores al 1 %."""
    umbral = mascara_canny(img, *canny) if canny else otsu(canal(img))
    ee = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    limpia = cv2.morphologyEx(cv2.morphologyEx(umbral, cv2.MORPH_OPEN, ee), cv2.MORPH_CLOSE, ee)
    if metodo == 'watershed':
        dist = cv2.distanceTransform(limpia, cv2.DIST_L2, 5)
        centros = np.uint8(dist > 0.5 * dist.max()) * 255
        _, marcas = cv2.connectedComponents(centros)
        marcas = marcas + 1
        marcas[(limpia > 0) & (centros == 0)] = 0
        regiones = cv2.watershed(img, marcas) - 1
        regiones[regiones < 1] = 0
    else:
        _, regiones = cv2.connectedComponents(limpia)
    minimo = 0.01 * limpia.size
    cajas = [cv2.boundingRect(np.uint8(regiones == r)) for r in range(1, regiones.max() + 1)
             if (regiones == r).sum() > minimo]
    return umbral, limpia, cajas


def aumentar(img, nivel=NIVEL, rng=None):
    """ADR-07: brillo y contraste, rotación, escala, oclusión y desenfoque gaussiano 3×3 en la mitad de los casos."""
    rng = rng or np.random.default_rng()
    brillo, contraste, angulo, escala, oclusion = NIVELES[nivel]
    h, w = img.shape[:2]
    out = cv2.convertScaleAbs(img, alpha=1 + rng.uniform(-contraste, contraste), beta=rng.uniform(-brillo, brillo))
    M = cv2.getRotationMatrix2D((w / 2, h / 2), rng.uniform(-angulo, angulo), 1 + rng.uniform(-escala, escala))
    out = cv2.warpAffine(out, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    ch, cw = int(h * np.sqrt(oclusion)), int(w * np.sqrt(oclusion))
    y, x = rng.integers(0, h - ch), rng.integers(0, w - cw)
    out[y:y + ch, x:x + cw] = out.mean(axis=(0, 1))
    return cv2.GaussianBlur(out, (3, 3), 0) if rng.random() < 0.5 else out
