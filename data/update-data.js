ibrahim adam
	
08:37 (0 minutes ago)
	
	
to me
const fs = require('fs');

const data = {
  lastUpdated: new Date().toISOString(),
  date: new Date().toISOString().split('T')[0]
};

fs.writeFileSync('data.json', JSON.stringify(data, null, 2));
console.log('Successfully updated data.json:', data);

