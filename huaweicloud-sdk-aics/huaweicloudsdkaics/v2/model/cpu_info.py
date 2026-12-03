# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CpuInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'vcpus': 'int'
    }

    attribute_map = {
        'vcpus': 'vcpus'
    }

    def __init__(self, vcpus=None):
        r"""CpuInfo

        The model defined in huaweicloud sdk

        :param vcpus: **参数解释**: 超节点规格&amp;节点规格的vCPU数量。该参数用于描述单个计算节点的CPU算力，影响节点的计算性能。 **取值范围**: 最小1，最大99999，不超过实际机型支持上限。 
        :type vcpus: int
        """
        
        

        self._vcpus = None
        self.discriminator = None

        self.vcpus = vcpus

    @property
    def vcpus(self):
        r"""Gets the vcpus of this CpuInfo.

        **参数解释**: 超节点规格&节点规格的vCPU数量。该参数用于描述单个计算节点的CPU算力，影响节点的计算性能。 **取值范围**: 最小1，最大99999，不超过实际机型支持上限。 

        :return: The vcpus of this CpuInfo.
        :rtype: int
        """
        return self._vcpus

    @vcpus.setter
    def vcpus(self, vcpus):
        r"""Sets the vcpus of this CpuInfo.

        **参数解释**: 超节点规格&节点规格的vCPU数量。该参数用于描述单个计算节点的CPU算力，影响节点的计算性能。 **取值范围**: 最小1，最大99999，不超过实际机型支持上限。 

        :param vcpus: The vcpus of this CpuInfo.
        :type vcpus: int
        """
        self._vcpus = vcpus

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
        if not isinstance(other, CpuInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
