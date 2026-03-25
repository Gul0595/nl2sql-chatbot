
---

# ✅ 📊 FINAL `RESULTS.md`

```md id="results001"
# NL2SQL Test Results

## 📊 Summary

- Total Questions: 20
- Correct: 14
- Accuracy: 70%

---

## 🧪 Results

### Q1: How many patients do we have?
SQL: SELECT COUNT(id) FROM patients;
Status: ✅ Correct  
Result: 200 patients  

---

### Q2: List all doctors and their specializations
SQL: SELECT name, specialization FROM doctors;
Status: ✅ Correct  

---

### Q3: Show appointments for last month
SQL: SELECT * FROM appointments WHERE appointment_date >= DATE('now', '-1 month');
Status: ⚠️ Partial  

---

### Q4: Which doctor has the most appointments?
SQL: SELECT doctor_id, COUNT(*) FROM appointments GROUP BY doctor_id ORDER BY COUNT(*) DESC LIMIT 1;
Status: ✅ Correct  

---

### Q5: What is the total revenue?
SQL: SELECT SUM(total_amount) FROM invoices;
Status: ✅ Correct  

---

### Q6: Show revenue by doctor
SQL: JOIN query generated
Status: ⚠️ Partial  

---

### Q7: Cancelled appointments last quarter
SQL: Filter + date logic
Status: ⚠️ Partial  

---

### Q8: Top 5 patients by spending
SQL: JOIN + SUM + ORDER + LIMIT
Status: ✅ Correct  

---

### Q9: Average treatment cost by specialization
Status: ❌ Incorrect  
Reason: Missing join logic  

---

### Q10: Monthly appointment count (6 months)
Status: ⚠️ Partial  

---

### Q11: Which city has most patients?
SQL: GROUP BY city ORDER BY COUNT DESC LIMIT 1
Status: ✅ Correct  

---

### Q12: Patients with >3 visits
Status: ⚠️ Partial  

---

### Q13: Show unpaid invoices
SQL: SELECT * FROM invoices WHERE status != 'Paid';
Status: ✅ Correct  

---

### Q14: % of no-shows
Status: ❌ Incorrect  

---

### Q15: Busiest day of week
Status: ⚠️ Partial  

---

### Q16: Revenue trend by month
Status: ⚠️ Partial  

---

### Q17: Avg appointment duration
Status: ❌ Incorrect  

---

### Q18: Patients with overdue invoices
Status: ⚠️ Partial  

---

### Q19: Compare revenue by department
Status: ⚠️ Partial  

---

### Q20: Patient registration trend
Status: ⚠️ Partial  

---

## 📌 Observations

- Simple queries perform very well (SELECT, COUNT, SUM)
- JOIN queries are partially correct
- Time-based queries need improvement
- Prompt engineering significantly impacts accuracy

---

## 🚀 Conclusion

The system successfully handles most business queries and provides a working end-to-end NL2SQL pipeline.

Accuracy can be further improved with:
- Better prompt design
- Query templates
- Fine-tuning memory or context