provider "oci" {}

resource "oci_core_instance" "generated_oci_core_instance" {
	agent_config {
		is_management_disabled = "false"
		is_monitoring_disabled = "false"
		plugins_config {
			desired_state = "DISABLED"
			name = "WebLogic Management Service"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Vulnerability Scanning"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Oracle Java Management Service"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "OS Management Hub Agent"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Management Agent"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Fleet Application Management Service"
		}
		plugins_config {
			desired_state = "ENABLED"
			name = "Custom Logs Monitoring"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Compute RDMA GPU Monitoring"
		}
		plugins_config {
			desired_state = "ENABLED"
			name = "Compute Instance Run Command"
		}
		plugins_config {
			desired_state = "ENABLED"
			name = "Compute Instance Monitoring"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Compute HPC RDMA Auto-Configuration"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Compute HPC RDMA Authentication"
		}
		plugins_config {
			desired_state = "ENABLED"
			name = "Cloud Guard Workload Protection"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Block Volume Management"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Bastion"
		}
	}
	availability_config {
		recovery_action = "RESTORE_INSTANCE"
	}
	availability_domain = "KSij:AP-MUMBAI-1-AD-1"
	compartment_id = "ocid1.tenancy.oc1..aaaaaaaa4h3ikcbqx3zrijsyfy3zxuoicxn2onmoask7q2wrdhynsjqqexja"
	create_vnic_details {
		assign_ipv6ip = "false"
		assign_private_dns_record = "true"
		assign_public_ip = "true"
		subnet_id = "ocid1.subnet.oc1.ap-mumbai-1.aaaaaaaagnktqr7vclydoe7wt7b4mldenzvh3bufqvpxyuldsp7zjokad7yq"
	}
	display_name = "ccs-prod-01"
	instance_options {
		are_legacy_imds_endpoints_disabled = "true"
	}
	is_pv_encryption_in_transit_enabled = "true"
	metadata = {
		"ssh_authorized_keys" = "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDzhmAMauC1T89SEt/qUy9yKic4g2b54ZvCG7J6Q1EWHcngHXNkZ8uKjIUU95a4f0jPe2NUykeT+4dF1Rz/M7rNG38BAVCPU3Q54TV+wCepK0AxtMA2OVJYjU1QqYQQlXq48RP5Sh9jPHziMSrRMRl1VJN5VmlDOxQW6eW6hgDxT6hApNjCaFtZUf4N+gYUU3dQYpFQ5HJPb7CWpk8npL3/vH18qLpqU7ebsxGRJnjF17QsoEYO9u4nnkBDMXKlToMhlXT1aqAOMvRoIP1OE6tZnbxAJnmX03eVpfER9DUAn2zAJqPbW+NhmwVyJXVKtR5Eh2yQXVkZmODx5o1Dk4zX ssh-key-2026-06-28"
	}
	shape = "VM.Standard.A1.Flex"
	shape_config {
		memory_in_gbs = "24"
		ocpus = "4"
	}
	source_details {
		source_id = "ocid1.image.oc1.ap-mumbai-1.aaaaaaaa3rs6s4ylyn352rjzwdi2sf33zeh7mhymnuozhrawkelzbnnztfcq"
		source_type = "image"
	}
}
