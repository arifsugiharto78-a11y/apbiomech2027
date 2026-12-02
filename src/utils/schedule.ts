import dates from '../data/dates.json';

export function formatMonth(month: string) {
  const [year, number] = month.split('-').map(Number);
  return new Intl.DateTimeFormat('en', { month: 'long', year: 'numeric', timeZone: 'UTC' })
    .format(new Date(Date.UTC(year, number - 1, 15)));
}

const opening = dates.find(row => row.id === 'registration-open');
export const registrationOpeningLabel = opening?.month ? formatMonth(opening.month) : 'To be announced';
export const registrationOpeningNotice = `Registration Opens in ${registrationOpeningLabel}`;
