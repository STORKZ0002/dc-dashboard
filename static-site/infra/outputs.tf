output "bucket_name" {
  value = aws_s3_bucket.website.bucket
}

output "bucket_arn" {
  value = aws_s3_bucket.website.arn
}

output "website_url" {
  value = aws_s3_bucket_website_configuration.website.website_endpoint
}
