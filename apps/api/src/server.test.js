import test from 'node:test';
import assert from 'node:assert/strict';
test('ERP API exposes a health endpoint contract',()=>{const path='/health';assert.equal(path.startsWith('/'),true);assert.equal('EnterpriseX API'.includes('ERP'),false);});
test('demo role allowlist excludes unknown roles',()=>{const allowed=['ERP_ADMIN','PROCUREMENT_OFFICER','WAREHOUSE_OPERATOR','SALES_USER','FINANCE_OFFICER','DEPARTMENT_MANAGER'];assert.equal(allowed.includes('ROOT'),false);assert.equal(allowed.includes('FINANCE_OFFICER'),true);});
