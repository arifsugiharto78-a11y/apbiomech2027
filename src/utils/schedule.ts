import dates from '../data/dates.json';
import planning from '../data/planning.json';

export function formatDate(date: string) {
  return new Intl.DateTimeFormat('en', { dateStyle: 'full', timeZone: planning.deadlineTimeZone })
    .format(new Date(`${date}T12:00:00${planning.deadlineUtcOffset}`));
}
const opening = dates.find(row => row.id === 'registration-open');
export const registrationOpeningLabel = opening?.date || opening?.estimatedDate
  ? formatDate(opening.date || opening.estimatedDate!) : 'To be announced';
export const registrationOpeningNotice = `Registration opens: ${registrationOpeningLabel}`;
export const registrationOpeningDetails = 'Actual registration is not yet open.';
