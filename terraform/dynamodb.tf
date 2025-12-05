# ============================================
# Cloud Resume Challenge - DynamoDB Configuration
# Visitor Counter Database
# ============================================

# DynamoDB Table for visitor counter
resource "aws_dynamodb_table" "visitor_counter" {
  name           = "${var.project_name}-visitor-counter"
  billing_mode   = "PAY_PER_REQUEST"  # On-demand pricing for cost efficiency
  hash_key       = "id"

  attribute {
    name = "id"
    type = "S"
  }

  # Enable point-in-time recovery for data protection
  point_in_time_recovery {
    enabled = true
  }

  # Server-side encryption
  server_side_encryption {
    enabled = true
  }

  tags = {
    Name = "${var.project_name}-visitor-counter"
  }
}

# Initialize the counter item
resource "aws_dynamodb_table_item" "visitor_count_init" {
  table_name = aws_dynamodb_table.visitor_counter.name
  hash_key   = aws_dynamodb_table.visitor_counter.hash_key

  item = <<ITEM
{
  "id": {"S": "visitor_count"},
  "visit_count": {"N": "0"}
}
ITEM

  lifecycle {
    ignore_changes = [item]
  }
}
