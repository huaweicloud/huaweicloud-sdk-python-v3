# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class WorkloadNodeVO:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'host_ip': 'str',
        'npu_topology_placement': 'str',
        'resource_requirement': 'ResourceRequirementVO'
    }

    attribute_map = {
        'host_ip': 'hostIp',
        'npu_topology_placement': 'npuTopologyPlacement',
        'resource_requirement': 'resourceRequirement'
    }

    def __init__(self, host_ip=None, npu_topology_placement=None, resource_requirement=None):
        r"""WorkloadNodeVO

        The model defined in huaweicloud sdk

        :param host_ip: **参数解释**：作业运行节点的IP地址。 **取值范围**：不涉及。
        :type host_ip: str
        :param npu_topology_placement: **参数解释**：NPU卡的资源使用拓扑信息，长度为4的十六进制编码，转为二进制后，1表示占用，0表示空闲。例如，16卡的机型中卡1和卡15被占用，其二进制为0100000000000001，返回的十六进制值为0x4001；8卡的机型中卡1和卡7被占用，其二进制为0000000001000001，返回的十六进制值为0x0041。 **取值范围**：不涉及。
        :type npu_topology_placement: str
        :param resource_requirement: 
        :type resource_requirement: :class:`huaweicloudsdkmodelarts.v1.ResourceRequirementVO`
        """
        
        

        self._host_ip = None
        self._npu_topology_placement = None
        self._resource_requirement = None
        self.discriminator = None

        if host_ip is not None:
            self.host_ip = host_ip
        if npu_topology_placement is not None:
            self.npu_topology_placement = npu_topology_placement
        if resource_requirement is not None:
            self.resource_requirement = resource_requirement

    @property
    def host_ip(self):
        r"""Gets the host_ip of this WorkloadNodeVO.

        **参数解释**：作业运行节点的IP地址。 **取值范围**：不涉及。

        :return: The host_ip of this WorkloadNodeVO.
        :rtype: str
        """
        return self._host_ip

    @host_ip.setter
    def host_ip(self, host_ip):
        r"""Sets the host_ip of this WorkloadNodeVO.

        **参数解释**：作业运行节点的IP地址。 **取值范围**：不涉及。

        :param host_ip: The host_ip of this WorkloadNodeVO.
        :type host_ip: str
        """
        self._host_ip = host_ip

    @property
    def npu_topology_placement(self):
        r"""Gets the npu_topology_placement of this WorkloadNodeVO.

        **参数解释**：NPU卡的资源使用拓扑信息，长度为4的十六进制编码，转为二进制后，1表示占用，0表示空闲。例如，16卡的机型中卡1和卡15被占用，其二进制为0100000000000001，返回的十六进制值为0x4001；8卡的机型中卡1和卡7被占用，其二进制为0000000001000001，返回的十六进制值为0x0041。 **取值范围**：不涉及。

        :return: The npu_topology_placement of this WorkloadNodeVO.
        :rtype: str
        """
        return self._npu_topology_placement

    @npu_topology_placement.setter
    def npu_topology_placement(self, npu_topology_placement):
        r"""Sets the npu_topology_placement of this WorkloadNodeVO.

        **参数解释**：NPU卡的资源使用拓扑信息，长度为4的十六进制编码，转为二进制后，1表示占用，0表示空闲。例如，16卡的机型中卡1和卡15被占用，其二进制为0100000000000001，返回的十六进制值为0x4001；8卡的机型中卡1和卡7被占用，其二进制为0000000001000001，返回的十六进制值为0x0041。 **取值范围**：不涉及。

        :param npu_topology_placement: The npu_topology_placement of this WorkloadNodeVO.
        :type npu_topology_placement: str
        """
        self._npu_topology_placement = npu_topology_placement

    @property
    def resource_requirement(self):
        r"""Gets the resource_requirement of this WorkloadNodeVO.

        :return: The resource_requirement of this WorkloadNodeVO.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.ResourceRequirementVO`
        """
        return self._resource_requirement

    @resource_requirement.setter
    def resource_requirement(self, resource_requirement):
        r"""Sets the resource_requirement of this WorkloadNodeVO.

        :param resource_requirement: The resource_requirement of this WorkloadNodeVO.
        :type resource_requirement: :class:`huaweicloudsdkmodelarts.v1.ResourceRequirementVO`
        """
        self._resource_requirement = resource_requirement

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, WorkloadNodeVO):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
