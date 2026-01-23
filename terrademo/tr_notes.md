## Dosyaların Anlamı (The Artifacts):

main.tf (The Blueprint): Senin inşaat planın. Google'a "Bana şu özelliklerde bir Storage Bucket ver" emrini verdiğin yer. Bu dosyayı sen yönetirsin.

.terraform/ Klasörü (The Plugins): `terraform init` komutunu çalıştırdığında oluştu. Terraform varsayılan olarak Google'ı tanımaz. Bu klasöre Google Provider (plugin) indirdi. Bu, Terraform'un GCP API'larıyla konuşmasını sağlayan "tercüman"dır.

terraform.tfstate (The State - EN ÖNEMLİSİ):  `terraform apply` dediğinde oluştu. Terraform'un beynidir. Senin kodun (main.tf) ile buluttaki gerçek kaynaklar (Real World Infrastructure) arasındaki eşleşmeyi burada tutar.

Örnek: "Cem'in kodundaki google_storage_bucket kaynağı, GCP'deki id=4123 olan bucket'a denk geliyor" bilgisini burada saklar.

terraform.tfstate.backup: terraform destroy komutunu çalıştırdığında, Terraform State'i güncelledi (kaynağı sildiği için state'ten çıkardı). Önceki durumu (bucket varkenki hali) güvenlik amacıyla bu dosyaya yedekledi.

## Süreç (The Workflow):

1. Init: "Gerekli malzemeleri (provider) indir."

2. Plan: "Kodu analiz et, GCP ile konuş ve ne yapacağını bana raporla (Simulation)."

3. Apply: "Raporu onaylıyorum, git ve kaynağı gerçekten oluştur (Execution)."

4. Destroy: "Kod ile oluşturduğun her şeyi geri al ve sil."