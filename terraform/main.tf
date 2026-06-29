provider "oci" {}

resource "oci_core_instance" "generated_oci_core_instance" {
	agent_config {
		is_management_disabled = "false"
		is_monitoring_disabled = "false"
		plugins_config {
			desired_state = "DISABLED"
			name = "Vulnerability Scanning"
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
			desired_state = "ENABLED"
			name = "Custom Logs Monitoring"
		}
		plugins_config {
			desired_state = "DISABLED"
			name = "Compute RDMA GPU Monitoring"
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
	display_name = "ccs-prod"
	instance_options {
		are_legacy_imds_endpoints_disabled = "true"
	}
	is_pv_encryption_in_transit_enabled = "true"
	metadata = {
		"ssh_authorized_keys" = "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDFkFM/Zyv273jmUCm9lesG9educIPHZjAiFiHRPEww1oj7riXQp7n22ismS0Nl5xSwUwTewyfbTbHEp8ZUwB4oOBvAU32CGtG70LOTIYWyvF/QKmN1BIhxFygoCx6nYFdlYt4SMcw28+adWG5tl0tabYhypLmXQpnZYZOgDZoUCI/CiPo4GfGWSwRWAAZYoBmZUU/eelnzJEhkSmpGLPRdSUptAhtwX8ges9IYF1Y6/e28z27weoEo2RIS5Is1T/BuyNI33nFKyvfJ7ucU6cWFd0YJhFaL8EB+LrL9Cx3lwlJ4f2WXhAdmB4G2fsvXzuisK7VPm56j73qsMqrt7jXh ssh-key-2026-06-29"
	}
	shape = "VM.Standard.A1.Flex"
	shape_config {
		memory_in_gbs = "6"
		ocpus = "1"
	}
	source_details {
		source_id = "ocid1.image.oc1.ap-mumbai-1.aaaaaaaa2gm4bht5gaf4ubvmimpprarmnceguytmzrfufmqfmmvpgyul6z5a"
		source_type = "image"
	}
}
