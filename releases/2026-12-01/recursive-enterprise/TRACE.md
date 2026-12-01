# Execution trace, every transaction in order

Generated from `record/case-index.json`. The signed bytes, logs and account states of every row are in the
two `record/*-trace.json.xz` files under the same index numbers.

## recursive-enterprise-base

127 transactions, 0 refused.

  0  ok       initialize synthetic SPL token and disposable freeze authority
  1  ok       setup: the customer registers as a principal with its own owner key
  2  ok       setup: the customer's financial book is opened
  3  ok       setup: the customer's public projection is opened
  4  ok       setup: the customer's owner token account is created
  5  ok       setup: the prime contractor registers as a principal with its own owner key
  6  ok       setup: the prime contractor's financial book is opened
  7  ok       setup: the prime contractor's public projection is opened
  8  ok       setup: the prime contractor's owner token account is created
  9  ok       setup: the integrator registers as a principal with its own owner key
 10  ok       setup: the integrator's financial book is opened
 11  ok       setup: the integrator's public projection is opened
 12  ok       setup: the integrator's owner token account is created
 13  ok       setup: supplier A registers as a principal with its own owner key
 14  ok       setup: supplier A's financial book is opened
 15  ok       setup: supplier A's public projection is opened
 16  ok       setup: supplier A's owner token account is created
 17  ok       setup: supplier B registers as a principal with its own owner key
 18  ok       setup: supplier B's financial book is opened
 19  ok       setup: supplier B's public projection is opened
 20  ok       setup: supplier B's owner token account is created
 21  ok       setup: supplier C registers as a principal with its own owner key
 22  ok       setup: supplier C's financial book is opened
 23  ok       setup: supplier C's public projection is opened
 24  ok       setup: supplier C's owner token account is created
 25  ok       setup: supplier D registers as a principal with its own owner key
 26  ok       setup: supplier D's financial book is opened
 27  ok       setup: supplier D's public projection is opened
 28  ok       setup: supplier D's owner token account is created
 29  ok       setup: lender 1 registers as a principal with its own owner key
 30  ok       setup: lender 1's financial book is opened
 31  ok       setup: lender 1's public projection is opened
 32  ok       setup: lender 1's owner token account is created
 33  ok       setup: lender 2 registers as a principal with its own owner key
 34  ok       setup: lender 2's financial book is opened
 35  ok       setup: lender 2's public projection is opened
 36  ok       setup: lender 2's owner token account is created
 37  ok       setup: lender 3 registers as a principal with its own owner key
 38  ok       setup: lender 3's financial book is opened
 39  ok       setup: lender 3's public projection is opened
 40  ok       setup: lender 3's owner token account is created
 41  ok       setup: credit issuer 1 registers as a principal with its own owner key
 42  ok       setup: credit issuer 1's financial book is opened
 43  ok       setup: credit issuer 1's public projection is opened
 44  ok       setup: credit issuer 1's owner token account is created
 45  ok       setup: credit issuer 2 registers as a principal with its own owner key
 46  ok       setup: credit issuer 2's financial book is opened
 47  ok       setup: credit issuer 2's public projection is opened
 48  ok       setup: credit issuer 2's owner token account is created
 49  ok       setup: credit issuer 3 registers as a principal with its own owner key
 50  ok       setup: credit issuer 3's financial book is opened
 51  ok       setup: credit issuer 3's public projection is opened
 52  ok       setup: credit issuer 3's owner token account is created
 53  ok       setup: the protocol registers as a principal with its own owner key
 54  ok       setup: the protocol's financial book is opened
 55  ok       setup: the protocol's public projection is opened
 56  ok       setup: the protocol's owner token account is created
 57  ok       setup: an unrelated account opens a token account
 58  ok       create protocol custody token account
 59  ok       owner allocates protocol capital without inventing token inflow
 60  ok       setup: the customer's own 1,030,000 arrives in its owner token account
 61  ok       setup: the customer's owner sets its budget to 1,020,000
 62  ok       setup: the customer's owner enrolls its agent until day 60
 63  ok       create issuer_1 custody token account
 64  ok       owner allocates issuer_1 capital without inventing token inflow
 65  ok       create and bind exact governed financier wallet
 66  ok       create lender_1 custody token account
 67  ok       prefund lender_1 token account before explicit allocation
 68  ok       owner allocates lender_1 capital without inventing token inflow
 69  ok       setup: lender 1 and credit issuer 1 open a facility: lender 1 will back up to 1,000,000 of credit issuer 1's credit at 8% a year
 70  ok       setup: the customer's owner and credit issuer 1 open a credit line of 1,020,000 at 12% a year
 71  ok       setup: the customer's owner permits its agent to order from the prime contractor only, on lender 1's facility only, up to 1,020,000 an order, until day 60
 72  ok       setup: the prime contractor's owner sets its budget to 765,000
 73  ok       setup: the prime contractor's owner enrolls its agent until day 60
 74  ok       create issuer_2 custody token account
 75  ok       owner allocates issuer_2 capital without inventing token inflow
 76  ok       create and bind exact governed financier wallet
 77  ok       create lender_2 custody token account
 78  ok       prefund lender_2 token account before explicit allocation
 79  ok       owner allocates lender_2 capital without inventing token inflow
 80  ok       setup: lender 2 and credit issuer 2 open a facility: lender 2 will back up to 750,000 of credit issuer 2's credit at 8% a year
 81  ok       setup: the prime contractor's owner and credit issuer 2 open a credit line of 765,000 at 12% a year
 82  ok       setup: the prime contractor's owner permits its agent to order from the integrator, supplier A, supplier B only, on lender 2's facility only, up to 408,000 an order, until day 60
 83  ok       setup: the integrator's owner sets its budget to 306,000
 84  ok       setup: the integrator's owner enrolls its agent until day 60
 85  ok       create issuer_3 custody token account
 86  ok       owner allocates issuer_3 capital without inventing token inflow
 87  ok       create and bind exact governed financier wallet
 88  ok       create lender_3 custody token account
 89  ok       prefund lender_3 token account before explicit allocation
 90  ok       owner allocates lender_3 capital without inventing token inflow
 91  ok       setup: lender 3 and credit issuer 3 open a facility: lender 3 will back up to 300,000 of credit issuer 3's credit at 8% a year
 92  ok       setup: the integrator's owner and credit issuer 3 open a credit line of 306,000 at 12% a year
 93  ok       setup: the integrator's owner permits its agent to order from supplier C, supplier D only, on lender 3's facility only, up to 183,600 an order, until day 60
 94  ok       day 0 ACCEPTED: the customer's agent orders 'outcome' from the prime contractor, maximum 1,000,000, backed by lender 1
 95  ok       day 0 ACCEPTED: the prime contractor's agent orders 'part-a' from supplier A, maximum 200,000, backed by lender 2
 96  ok       day 0 ACCEPTED: the prime contractor's agent orders 'part-b' from supplier B, maximum 150,000, backed by lender 2
 97  ok       day 0 ACCEPTED: the prime contractor's agent orders 'subsystem' from the integrator, maximum 400,000, backed by lender 2
 98  ok       day 0 ACCEPTED: the integrator's agent orders 'part-c' from supplier C, maximum 180,000, backed by lender 3
 99  ok       day 0 ACCEPTED: the integrator's agent orders 'part-d' from supplier D, maximum 120,000, backed by lender 3
100  ok       day 10: supplier C reports 'part-c' delivered in full, 180,000
101  ok       day 10 ACCEPTED: an outside key collects supplier C's 180,000 straight from lender 3's wallet
102  ok       day 10: supplier D reports 'part-d' delivered in full, 120,000
103  ok       day 10 ACCEPTED: an outside key collects supplier D's 120,000 straight from lender 3's wallet
104  ok       day 20: the integrator reports 'subsystem' delivered in full, 400,000
105  ok       day 20 ACCEPTED: an outside key collects the integrator's 400,000 straight from lender 2's wallet
106  ok       day 20: supplier A reports 'part-a' delivered in full, 200,000
107  ok       day 20 ACCEPTED: an outside key collects supplier A's 200,000 straight from lender 2's wallet
108  ok       day 20: supplier B reports 'part-b' delivered in full, 150,000
109  ok       day 20 ACCEPTED: an outside key collects supplier B's 150,000 straight from lender 2's wallet
110  ok       day 20: the integrator's owner repays credit issuer 3 for 'part-c' with 10 days of interest; the order's records close
111  ok       day 20: the integrator's owner repays credit issuer 3 for 'part-d' with 10 days of interest; the order's records close
112  ok       day 20: credit issuer 3's owner moves the 300,887 its buyer repaid out of its custody
113  ok       day 20: credit issuer 3 repays lender 3 300,000 plus 657 interest for 10 days
114  ok       day 20: lender 3's owner withdraws everything that is free, 300,592
115  ok       day 30: the prime contractor reports 'outcome' delivered in full, 1,000,000
116  ok       day 30 ACCEPTED: an outside key collects the prime contractor's 1,000,000 straight from lender 1's wallet
117  ok       day 30: the prime contractor's owner repays credit issuer 2 for 'part-a' with 10 days of interest; the order's records close
118  ok       day 30: the prime contractor's owner repays credit issuer 2 for 'part-b' with 10 days of interest; the order's records close
119  ok       day 30: the prime contractor's owner repays credit issuer 2 for 'subsystem' with 10 days of interest; the order's records close
120  ok       day 30: credit issuer 2's owner moves the 752,220 its buyer repaid out of its custody
121  ok       day 30: credit issuer 2 repays lender 2 750,000 plus 1,643 interest for 10 days
122  ok       day 30: lender 2's owner withdraws everything that is free, 751,479
123  ok       day 45: the customer's owner repays credit issuer 1 for 'outcome' with 15 days of interest; the order's records close
124  ok       day 45: credit issuer 1's owner moves the 1,004,438 its buyer repaid out of its custody
125  ok       day 45: credit issuer 1 repays lender 1 1,000,000 plus 3,287 interest for 15 days
126  ok       day 45: lender 1's owner withdraws everything that is free, 1,002,959

## recursive-enterprise-stress

177 transactions, 25 refused.

  0  ok       initialize synthetic SPL token and disposable freeze authority
  1  ok       setup: the customer registers as a principal with its own owner key
  2  ok       setup: the customer's financial book is opened
  3  ok       setup: the customer's public projection is opened
  4  ok       setup: the customer's owner token account is created
  5  ok       setup: the prime contractor registers as a principal with its own owner key
  6  ok       setup: the prime contractor's financial book is opened
  7  ok       setup: the prime contractor's public projection is opened
  8  ok       setup: the prime contractor's owner token account is created
  9  ok       setup: the integrator registers as a principal with its own owner key
 10  ok       setup: the integrator's financial book is opened
 11  ok       setup: the integrator's public projection is opened
 12  ok       setup: the integrator's owner token account is created
 13  ok       setup: supplier A registers as a principal with its own owner key
 14  ok       setup: supplier A's financial book is opened
 15  ok       setup: supplier A's public projection is opened
 16  ok       setup: supplier A's owner token account is created
 17  ok       setup: supplier B registers as a principal with its own owner key
 18  ok       setup: supplier B's financial book is opened
 19  ok       setup: supplier B's public projection is opened
 20  ok       setup: supplier B's owner token account is created
 21  ok       setup: supplier C registers as a principal with its own owner key
 22  ok       setup: supplier C's financial book is opened
 23  ok       setup: supplier C's public projection is opened
 24  ok       setup: supplier C's owner token account is created
 25  ok       setup: supplier D registers as a principal with its own owner key
 26  ok       setup: supplier D's financial book is opened
 27  ok       setup: supplier D's public projection is opened
 28  ok       setup: supplier D's owner token account is created
 29  ok       setup: lender 1 registers as a principal with its own owner key
 30  ok       setup: lender 1's financial book is opened
 31  ok       setup: lender 1's public projection is opened
 32  ok       setup: lender 1's owner token account is created
 33  ok       setup: lender 2 registers as a principal with its own owner key
 34  ok       setup: lender 2's financial book is opened
 35  ok       setup: lender 2's public projection is opened
 36  ok       setup: lender 2's owner token account is created
 37  ok       setup: lender 3 registers as a principal with its own owner key
 38  ok       setup: lender 3's financial book is opened
 39  ok       setup: lender 3's public projection is opened
 40  ok       setup: lender 3's owner token account is created
 41  ok       setup: credit issuer 1 registers as a principal with its own owner key
 42  ok       setup: credit issuer 1's financial book is opened
 43  ok       setup: credit issuer 1's public projection is opened
 44  ok       setup: credit issuer 1's owner token account is created
 45  ok       setup: credit issuer 2 registers as a principal with its own owner key
 46  ok       setup: credit issuer 2's financial book is opened
 47  ok       setup: credit issuer 2's public projection is opened
 48  ok       setup: credit issuer 2's owner token account is created
 49  ok       setup: credit issuer 3 registers as a principal with its own owner key
 50  ok       setup: credit issuer 3's financial book is opened
 51  ok       setup: credit issuer 3's public projection is opened
 52  ok       setup: credit issuer 3's owner token account is created
 53  ok       setup: the protocol registers as a principal with its own owner key
 54  ok       setup: the protocol's financial book is opened
 55  ok       setup: the protocol's public projection is opened
 56  ok       setup: the protocol's owner token account is created
 57  ok       setup: an unrelated account opens a token account
 58  ok       create protocol custody token account
 59  ok       owner allocates protocol capital without inventing token inflow
 60  ok       setup: the customer's own 1,030,000 arrives in its owner token account
 61  ok       setup: the customer's owner sets its budget to 1,020,000
 62  ok       setup: the customer's owner enrolls its agent until day 60
 63  ok       create issuer_1 custody token account
 64  ok       owner allocates issuer_1 capital without inventing token inflow
 65  ok       create and bind exact governed financier wallet
 66  ok       create lender_1 custody token account
 67  ok       prefund lender_1 token account before explicit allocation
 68  ok       owner allocates lender_1 capital without inventing token inflow
 69  ok       setup: lender 1 and credit issuer 1 open a facility: lender 1 will back up to 1,000,000 of credit issuer 1's credit at 8% a year
 70  ok       setup: the customer's owner and credit issuer 1 open a credit line of 1,020,000 at 12% a year
 71  ok       setup: the customer's owner permits its agent to order from the prime contractor only, on lender 1's facility only, up to 1,020,000 an order, until day 60
 72  ok       setup: the prime contractor's owner sets its budget to 765,000
 73  ok       setup: the prime contractor's owner enrolls its agent until day 60
 74  ok       create issuer_2 custody token account
 75  ok       owner allocates issuer_2 capital without inventing token inflow
 76  ok       create and bind exact governed financier wallet
 77  ok       create lender_2 custody token account
 78  ok       prefund lender_2 token account before explicit allocation
 79  ok       owner allocates lender_2 capital without inventing token inflow
 80  ok       setup: lender 2 and credit issuer 2 open a facility: lender 2 will back up to 800,000 of credit issuer 2's credit at 8% a year
 81  ok       setup: the prime contractor's owner and credit issuer 2 open a credit line of 816,000 at 12% a year
 82  ok       setup: the prime contractor's owner permits its agent to order from the integrator, supplier A, supplier B only, on lender 2's facility only, up to 408,000 an order, until day 60
 83  ok       setup: the integrator's owner sets its budget to 311,100
 84  ok       setup: the integrator's owner enrolls its agent until day 60
 85  ok       create issuer_3 custody token account
 86  ok       owner allocates issuer_3 capital without inventing token inflow
 87  ok       create and bind exact governed financier wallet
 88  ok       create lender_3 custody token account
 89  ok       prefund lender_3 token account before explicit allocation
 90  ok       owner allocates lender_3 capital without inventing token inflow
 91  ok       setup: lender 3 and credit issuer 3 open a facility: lender 3 will back up to 305,000 of credit issuer 3's credit at 8% a year
 92  ok       setup: the integrator's owner and credit issuer 3 open a credit line of 311,100 at 12% a year
 93  ok       setup: the integrator's owner permits its agent to order from supplier C, supplier D only, on lender 3's facility only, up to 183,600 an order, until day 60
 94  ok       day 0 ACCEPTED: the customer's agent orders 'outcome' from the prime contractor, maximum 1,000,000, backed by lender 1; an inspector's report will set the bill
 95  ok       day 0 ACCEPTED: the prime's agent orders 'part-a' from supplier A, maximum 200,000, backed by lender 2
 96  ok       day 0 ACCEPTED: the prime's agent orders 'part-b' from supplier B, maximum 150,000, backed by lender 2
 97  ok       the prime's owner raises its budget by one unit to 765,001, so the next refusal has one cause
 98  REFUSED  authority refused: the prime's agent orders 'subsystem' at 400,001; with its interest room that is one unit above the agent's per-order limit of 408,000  [principal_registry: PerOperationLimit 6011]
 99  REFUSED  authority refused: the integrator's agent signs the prime's 'subsystem' order in the prime agent's place  [principal_registry: CredentialKey 6005]
100  REFUSED  authority refused: the prime's agent orders 10,000 from supplier C, a registered seller its permission does not name; supplier C signs  [principal_registry: IntentMismatch 6010]
101  ok       the prime's owner lowers its budget by one unit to 764,999
102  REFUSED  authority refused: the prime's agent orders 'subsystem' (400,000 plus 8,000 interest room) when the owner's budget has 407,999 left  [principal_registry: BudgetExhausted 6012]
103  ok       the prime's owner restores its budget to 765,000
104  REFUSED  redirect refused: the prime's agent names lender 1's facility and wallet, which back the customer's order, as the backing for its own 'subsystem' purchase; the prime has no credit line on that facility  [claims_core: FundingFacility 6025]
105  ok       day 0 ACCEPTED: the prime's agent orders 'subsystem' from the integrator, maximum 400,000, backed by lender 2
106  ok       day 0 ACCEPTED: the integrator's agent orders 'part-c' from supplier C, maximum 180,000, backed by lender 3
107  REFUSED  double pledge refused: the integrator's agent orders 'part-d' at 120,001 when lender 3's wallet has 120,000 not already promised  [claims_core: FundingCashShortfall 6033]
108  REFUSED  rehypothecation refused: the integrator's agent names lender 2's wallet, where 400,000 is promised to the integrator, as the cash behind its own 'part-d' order on lender 3's facility; an order can name only the wallet its facility is bound to  [claims_core: FundingFacility 6025]
109  ok       day 0 ACCEPTED: the integrator's agent orders 'part-d' from supplier D, maximum 120,000; exactly lender 3's remaining free cash
110  ok       lender 3 and credit issuer 3 open a second facility of 50,000 on the same lender 3 wallet
111  ok       the integrator's owner and credit issuer 3 open a second credit line of 51,000 on that facility
112  ok       setup: the integrator's owner permits its agent to order from supplier C only, on lender 3's second facility only, up to 51,000 an order, until day 60
113  REFUSED  double pledge refused: the integrator's agent orders 5,000 from supplier C on lender 3's second facility; the facility has room, the wallet behind it is already fully promised  [claims_core: FundingCashShortfall 6033]
114  ok       the integrator opens an empty token account for a lending custody of its own
115  REFUSED  rehypothecation refused: the integrator's owner opens a lending custody and counts the 400,000 the prime's order may pay it as cash; the custody's token account is empty  [claims_core: FundingCashShortfall 6033]
116  ok       ACCEPTED: the same custody opened with the cash it actually holds, 0
117  ok       day 5: the integrator's owner replaces its agent's key
118  ok       day 10: supplier C reports 'part-c' delivered in full, 180,000; the agent key that placed the order no longer exists
119  REFUSED  redirect refused: collection of supplier C's 180,000 with the payee swapped to the integrator's own token account  [claims_core: FundingTokenRouting 6035]
120  REFUSED  redirect refused: collection of 180,001 when supplier C earned 180,000  [claims_core: FundingTerms 6031]
121  REFUSED  redirect refused: collection of 1 unit against supplier D's order using supplier C's delivery record; supplier D has delivered nothing  [claims_core: FundingRun 6028]
122  ok       day 10 ACCEPTED: an outside key collects supplier C's 180,000 straight from lender 3's wallet
123  REFUSED  failed delivery, before expiry refused: an outside key releases the 120,000 held for supplier D's order, which supplier D has not delivered and has not given up  [claims_core: FundingReleaseAuthority 6043]
124  REFUSED  failed delivery, before expiry refused: the integrator's owner, the buyer, signs the release of supplier D's 120,000 in the seller's place  [claims_core: FundingReleaseAuthority 6043]
125  ok       day 15: the prime's owner revokes the agent that placed its three orders
126  ok       day 15: the prime's owner raises its budget by 1,020 for one spare part
127  ok       day 15: the prime's owner enrolls a second agent until day 60
128  ok       setup: the prime contractor's owner permits its agent to order from supplier B only, on lender 2's facility only, up to 1,020 an order, until day 60
129  REFUSED  authority refused: the prime's revoked agent orders a 1,000 spare part from supplier B under its old permission  [principal_registry: CredentialInactive 6004]
130  ok       day 15 ACCEPTED: the prime's second agent orders 'spare-part' from supplier B, maximum 1,000, backed by lender 2
131  ok       day 20: the integrator reports 270,000 of 'subsystem' delivered; supplier D's piece is missing; the agent that placed this order is revoked
132  ok       day 20: supplier A reports 'part-a' delivered in full, 200,000
133  REFUSED  redirect refused: collection of supplier A's 200,000 with the payee swapped to the prime's own token account  [claims_core: FundingTokenRouting 6035]
134  REFUSED  redirect refused: lender 2's wallet is asked to sign supplier A's collection plus a second transfer of 1 unit to the prime  [principal_registry: FundingAction 6030]
135  REFUSED  redirect refused: lender 2's owner asks its wallet directly to send it the 270,000 the integrator has earned, without the Registry's authorization  [swig: PermissionDeniedProgramExecInvalidInstruction 3033]
136  REFUSED  redirect refused: collection of supplier A's 200,000 naming lender 1's cash record and token account, which back the customer's order, as the source  [claims_core: FundingTerms 6031]
137  REFUSED  residual refused: lender 2's owner withdraws 49,001 when 49,000 is free and 751,000 is promised  [claims_core: FundingCashShortfall 6033]
138  ok       day 20 ACCEPTED: lender 2's owner withdraws exactly its free 49,000
139  ok       day 20 ACCEPTED: an outside key collects supplier A's 200,000 straight from lender 2's wallet; the agent that placed the order is revoked
140  ok       day 20: supplier B reports 'part-b' delivered in full, 150,000
141  ok       day 20 ACCEPTED: an outside key collects supplier B's 150,000 from lender 2's wallet
142  ok       day 20: supplier B reports 'spare-part' delivered, 1,000
143  ok       day 20 ACCEPTED: an outside key collects supplier B's 1,000 from lender 2's wallet
144  ok       day 20 ACCEPTED: an outside key collects the integrator's 270,000 from lender 2's wallet
145  REFUSED  partial delivery refused: lender 2's owner withdraws 1 unit of the 130,000 still held for the undelivered part of 'subsystem'  [claims_core: FundingCashShortfall 6033]
146  ok       day 20 ACCEPTED: the integrator gives up the 130,000 of 'subsystem' it will not deliver
147  REFUSED  residual refused: lender 2's owner withdraws 130,001 when the released 130,000 is free  [claims_core: FundingCashShortfall 6033]
148  ok       day 20 ACCEPTED: lender 2's owner withdraws the released 130,000 the same day
149  ok       day 20: the integrator's owner repays credit issuer 3 for 'part-c' with 10 days of interest; the order's records close
150  ok       day 20: credit issuer 3's owner moves the 180,532 its buyer repaid out of its custody
151  ok       day 20: credit issuer 3 repays lender 3 180,000 plus 394 interest for 10 days
152  ok       day 20: lender 3's owner withdraws everything that is free, 180,355
153  REFUSED  failed delivery refused: lender 3's owner withdraws 1 unit of the 120,000 still held for supplier D's order  [claims_core: FundingCashShortfall 6033]
154  REFUSED  partial delivery refused: the prime signs its own report of 1,000,000 delivered in the inspector's place  [claims_core: BillingSignature 6063]
155  ok       day 30: an outside key submits the inspector's signed report: 850,000 delivered
156  ok       day 30: an outside key submits the prime's signed claim for the full 1,000,000
157  ok       day 30: an outside key finalizes the bill at the smallest of maximum, claim and report, 850,000; the other 150,000 is released in the same step
158  REFUSED  partial delivery refused: collection of 850,001 for the prime when the bill is 850,000  [claims_core: FundingTerms 6031]
159  ok       day 30 ACCEPTED: an outside key collects the prime's 850,000 straight from lender 1's wallet
160  ok       limit shown, ACCEPTED: the prime's owner sends 100,000 of the 850,000 it just collected to an unrelated account while it owes credit issuer 2 621,000 plus interest; no program holds a coordinator's receipts for its creditors
161  ok       the unrelated account sends the 100,000 back to the prime
162  ok       day 30 ACCEPTED: lender 1's owner withdraws the released 150,000 the same day
163  ok       day 30: the prime's owner repays credit issuer 2 for 'part-a' with 10 days of interest; the order's records close
164  ok       day 30: the prime's owner repays credit issuer 2 for 'part-b' with 10 days of interest; the order's records close
165  ok       day 30: the prime's owner repays credit issuer 2 for 'spare-part' with 10 days of interest; the order's records close
166  ok       day 30: the prime's owner repays credit issuer 2 for 'subsystem' with 10 days of interest; the order's records close
167  ok       day 30: credit issuer 2's owner moves the 622,838 its buyer repaid out of its custody
168  ok       day 30: credit issuer 2 repays lender 2 621,000 plus 1,361 interest for 10 days
169  ok       day 30: lender 2's owner withdraws everything that is free, 622,225
170  ok       day 45: the customer's owner repays credit issuer 1 850,000 with 15 days of interest
171  ok       day 45: the settled customer order, its bill, its delivery record and its repayment record close
172  ok       day 45: credit issuer 1's owner moves the 853,772 its buyer repaid out of its custody
173  ok       day 45: credit issuer 1 repays lender 1 850,000 plus 2,794 interest for 15 days
174  ok       day 45: lender 1's owner withdraws everything that is free, 852,515
175  ok       day 61 ACCEPTED: an outside key releases the 120,000 held for supplier D's expired order and closes it; supplier D signs nothing and is paid nothing
176  ok       day 61 ACCEPTED: lender 3's owner withdraws the 120,000 that was held for supplier D

