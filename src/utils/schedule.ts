import dates from '../data/dates.json';

export function formatDate(date: string) {
  return new Intl.DateTimeFormat('en', { dateStyle: 'full', timeZone: 'Asia/Jakarta' })
    .format(new Date(`${date}T12:00:00+07:00`));
}
const opening = dates.find(row => row.id === 'registration-open');
export const registrationOpeningLabel = opening?.date || opening?.estimatedDate
  ? formatDate(opening.date || opening.estimatedDate!) : 'To be announced';
export const registrationOpeningNotice = `Proposed registration opening: ${registrationOpeningLabel}`;
export const registrationOpeningDetails = 'The proposed opening date awaits committee approval. Actual registration is not yet open.';
const presenter = dates.find(row => row.id === 'presenter-registration');
export const presenterRegistrationLabel = presenter?.date || presenter?.estimatedDate
  ? formatDate(presenter.date || presenter.estimatedDate!) : 'To be announced';
