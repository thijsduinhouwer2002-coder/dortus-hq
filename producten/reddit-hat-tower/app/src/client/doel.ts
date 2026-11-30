// Het doel in beeld tijdens de ronde: "7 to beat u/naam", een feestje als je iemand inhaalt,
// en op een breed scherm de ranglijst van vandaag ernaast, waarin je eigen rij live meeklimt.
import {type DoelRij, doelStand, ingehaald, kortNaam} from '../shared/doel.ts'
import {B, type Beeld, CX} from './basis.ts'
import * as geluid from './geluid.ts'
import {tekst} from './grot.ts'

const INHAAL_MS = 1400

type Inhaal = {kop: string; sub: string; sinds: number}

export class Doel {
  rijen: DoelRij[] = []
  private inhaal: Inhaal | null = null
  private bumpSinds = -9999
  private lijstHoeden = -1

  zet(rijen: DoelRij[]): void {
    this.rijen = rijen
    this.inhaal = null
    this.lijstHoeden = -1
  }

  /** Na een slok: haalde je iemand in? Dan een feestje in beeld en een klank. */
  na(voor: number, na: number, beeld: Beeld, nu: number): void {
    const weg = ingehaald(this.rijen, voor, na)
    const wie = weg[0]
    if (!wie) return
    const stand = doelStand(this.rijen, na)
    let kop = `PASSED ${kortNaam(wie.naam, 18)}!`
    if (wie.jij)
      kop = wie.naam === 'your best ever' ? 'NEW BEST!' : 'BEAT YOUR RUN!'
    else if (stand.plek === 1) kop = 'TOP OF TODAY!'
    const sub =
      stand.plek === 1
        ? weg.length > 1
          ? `you passed ${weg.length} towers`
          : `you passed ${kortNaam(wie.naam)}`
        : `place ${stand.plek} now`
    this.inhaal = {kop, sub, sinds: nu}
    this.bumpSinds = nu
    beeld.schermDeeltjes.strooi('goud', CX, 190, 26, 1.6)
    beeld.schermDeeltjes.strooi('vonk', CX, 190, 14, 1.3)
    geluid.inhaal(stand.plek === 1)
  }

  /** Het bordje onder de teller en het feestje. `midden` volgt de teller (die wijkt uit voor een hoge toren). */
  teken(
    ctx: CanvasRenderingContext2D,
    hoeden: number,
    midden: number,
    nu: number,
  ): void {
    if (this.rijen.length === 0) return
    const s = doelStand(this.rijen, hoeden)
    const b = nu - this.bumpSinds
    const pop = b < 260 ? 1 + 0.18 * Math.sin((b / 260) * Math.PI) : 1
    let kop: string
    let sub: string
    let kleur = '#ffe066'
    if (s.volgende) {
      kop = `${s.volgende.hoeden} to beat`
      sub = s.volgende.jij
        ? s.volgende.naam
        : `${kortNaam(s.volgende.naam)}, #${s.plekVolgende}`
    } else {
      kop = '#1 today'
      sub = 'keep stacking'
      kleur = '#8ff0c4'
    }
    ctx.save()
    ctx.translate(midden, 96)
    ctx.scale(pop, pop)
    ctx.font = '24px "Lilita One", sans-serif'
    const b1 = ctx.measureText(kop).width
    ctx.font = '17px "Lilita One", sans-serif'
    const b2 = ctx.measureText(sub).width
    const w = Math.min(B - 16, Math.max(b1, b2) + 28)
    ctx.fillStyle = 'rgba(36, 17, 10, 0.72)'
    ctx.strokeStyle = 'rgba(255, 201, 60, 0.55)'
    ctx.lineWidth = 2
    ctx.beginPath()
    ctx.roundRect(-w / 2, -4, w, 56, 14)
    ctx.fill()
    ctx.stroke()
    tekst(ctx, kop, 0, 0, 24, 'center', kleur)
    tekst(ctx, sub, 0, 28, 17, 'center', '#fff6e6')
    ctx.restore()

    const i = this.inhaal
    if (!i) return
    const t = nu - i.sinds
    if (t > INHAAL_MS) {
      this.inhaal = null
      return
    }
    const veer =
      t < 180 ? 0.4 + (0.6 * t) / 180 + 0.25 * Math.sin((t / 180) * Math.PI) : 1
    const op = t > INHAAL_MS - 300 ? (t - (INHAAL_MS - 300)) / 300 : 0
    ctx.save()
    ctx.globalAlpha = 1 - op
    ctx.translate(CX, 172 - op * 24)
    // Een lange naam past altijd: dan wordt de regel kleiner.
    ctx.font = '40px "Lilita One", sans-serif'
    const pas = Math.min(1, (B - 24) / ctx.measureText(i.kop).width)
    ctx.scale(veer * pas, veer * pas)
    tekst(ctx, i.kop, 0, 0, 40, 'center', '#ffc93c')
    tekst(ctx, i.sub, 0, 46, 24, 'center', '#fff6e6')
    ctx.restore()
  }

  /** De ranglijst naast het spel (alleen zichtbaar op een breed scherm). */
  lijst(el: HTMLElement, hoeden: number | undefined): void {
    const sleutel = hoeden ?? -2
    if (sleutel === this.lijstHoeden) return
    this.lijstHoeden = sleutel
    const rijen = this.rijen.filter(r => !r.jij).slice(0, 8)
    type Rij = {naam: string; hoeden: number; jij: boolean}
    const alle: Rij[] = rijen.map(r => ({...r, jij: false}))
    if (hoeden !== undefined) {
      const s = doelStand(rijen, hoeden)
      alle.splice(s.plek - 1, 0, {naam: 'you', hoeden, jij: true})
    }
    el.replaceChildren(
      ...alle.slice(0, 9).map(r => {
        const li = document.createElement('li')
        if (r.jij) li.className = 'jij'
        const n = document.createElement('span')
        n.textContent = kortNaam(r.naam, 18)
        const h = document.createElement('b')
        h.textContent = String(r.hoeden)
        li.append(n, h)
        return li
      }),
    )
    if (alle.length === 0) {
      const li = document.createElement('li')
      li.className = 'leeg'
      li.textContent = 'No towers yet today. Be the first.'
      el.append(li)
    }
  }
}
