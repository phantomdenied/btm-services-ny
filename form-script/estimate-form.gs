// Emails estimate requests from the BTM Services NY website, with photos, to Tyler.
// Runs inside his own Google account. It can only send to the address below.
const SEND_TO = 'tyler@btmservicesny.com'
const MOST_PER_HOUR = 30
const MOST_PHOTOS = 5

function doPost(request) {
  try {
    const form = JSON.parse(request.postData.contents)
    if (form.trap) return answer(true) // a spam bot filled in the hidden box

    const line = (value, most) => String(value || '').replace(/\s+/g, ' ').trim().slice(0, most)
    const name = line(form.name, 80)
    const phone = line(form.phone, 30)
    const email = line(form.email, 120)
    const town = line(form.town, 80)
    const service = line(form.service, 40)
    const details = String(form.details || '').trim().slice(0, 1500)
    if (!name || !town || !details || !(phone || email)) return answer(false)

    const cache = CacheService.getScriptCache()
    const sent = Number(cache.get('sent') || 0)
    if (sent >= MOST_PER_HOUR) return answer(false)
    cache.put('sent', String(sent + 1), 3600)

    const photos = (Array.isArray(form.photos) ? form.photos : []).slice(0, MOST_PHOTOS)
      .map((photo, i) => Utilities.newBlob(Utilities.base64Decode(photo), 'image/jpeg', `photo-${i + 1}.jpg`))

    const message = {
      to: SEND_TO,
      name: 'BTM website',
      subject: `Estimate request: ${service} in ${town}`,
      body: [`Name: ${name}`, `Phone: ${phone || '-'}`, `Email: ${email || '-'}`, `Town: ${town}`,
        `Service: ${service}`, `Photos: ${photos.length}`, '', details].join('\n'),
      attachments: photos
    }
    if (/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(email)) message.replyTo = email
    MailApp.sendEmail(message)
    return answer(true)
  } catch (error) {
    console.error(error)
    return answer(false)
  }
}

function answer(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok })).setMimeType(ContentService.MimeType.JSON)
}

// Run this once from the editor to give permission and get a test email
function sendTest() {
  MailApp.sendEmail(SEND_TO, 'Website form test', 'The website form is allowed to send you email.')
}
