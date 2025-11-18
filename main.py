vp = 40
vn = 35
fp = 15
fn = 10

acuracia = vp + vn / (vp + vn + fp + fn)
sensibilidade = vp / (vp + fn)
especificidade = vn / (vn + fp)
precisao = vp / (vp + fp)
f_score = 2 * (precisao * sensibilidade) / (precisao + sensibilidade)

print(f"Acurácia: {acuracia:.2f}\nSensibilidade: {sensibilidade:.2f}\nEspecificidade: {especificidade:.2f}\nPrecisão: {precisao:.2f}\nF-Score: {f_score:.2f}")
