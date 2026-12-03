# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreRuntimeSpecsReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cpu_milli_cores': 'int',
        'memory_size': 'int'
    }

    attribute_map = {
        'cpu_milli_cores': 'cpu_milli_cores',
        'memory_size': 'memory_size'
    }

    def __init__(self, cpu_milli_cores=None, memory_size=None):
        r"""CoreRuntimeSpecsReq

        The model defined in huaweicloud sdk

        :param cpu_milli_cores: **参数解释**: CPU规格（单位：毫核 millicores，1 核 &#x3D; 1000 毫核）。 **约束限制**: 必须是调用/v1/core/runtime-specs接口返回的当前租户允许的CPU规格取值之一。 **取值范围**: 1000 - 16000。 **默认取值**: 不涉及。 
        :type cpu_milli_cores: int
        :param memory_size: **参数解释**: 内存规格（单位：MiB，1 GB &#x3D; 1024 MiB）。 **约束限制**: 必须是调用/v1/core/runtime-specs接口返回的当前租户允许的内存规格取值之一。 **取值范围**: 512 - 32768。 **默认取值**: 不涉及。 
        :type memory_size: int
        """
        
        

        self._cpu_milli_cores = None
        self._memory_size = None
        self.discriminator = None

        if cpu_milli_cores is not None:
            self.cpu_milli_cores = cpu_milli_cores
        if memory_size is not None:
            self.memory_size = memory_size

    @property
    def cpu_milli_cores(self):
        r"""Gets the cpu_milli_cores of this CoreRuntimeSpecsReq.

        **参数解释**: CPU规格（单位：毫核 millicores，1 核 = 1000 毫核）。 **约束限制**: 必须是调用/v1/core/runtime-specs接口返回的当前租户允许的CPU规格取值之一。 **取值范围**: 1000 - 16000。 **默认取值**: 不涉及。 

        :return: The cpu_milli_cores of this CoreRuntimeSpecsReq.
        :rtype: int
        """
        return self._cpu_milli_cores

    @cpu_milli_cores.setter
    def cpu_milli_cores(self, cpu_milli_cores):
        r"""Sets the cpu_milli_cores of this CoreRuntimeSpecsReq.

        **参数解释**: CPU规格（单位：毫核 millicores，1 核 = 1000 毫核）。 **约束限制**: 必须是调用/v1/core/runtime-specs接口返回的当前租户允许的CPU规格取值之一。 **取值范围**: 1000 - 16000。 **默认取值**: 不涉及。 

        :param cpu_milli_cores: The cpu_milli_cores of this CoreRuntimeSpecsReq.
        :type cpu_milli_cores: int
        """
        self._cpu_milli_cores = cpu_milli_cores

    @property
    def memory_size(self):
        r"""Gets the memory_size of this CoreRuntimeSpecsReq.

        **参数解释**: 内存规格（单位：MiB，1 GB = 1024 MiB）。 **约束限制**: 必须是调用/v1/core/runtime-specs接口返回的当前租户允许的内存规格取值之一。 **取值范围**: 512 - 32768。 **默认取值**: 不涉及。 

        :return: The memory_size of this CoreRuntimeSpecsReq.
        :rtype: int
        """
        return self._memory_size

    @memory_size.setter
    def memory_size(self, memory_size):
        r"""Sets the memory_size of this CoreRuntimeSpecsReq.

        **参数解释**: 内存规格（单位：MiB，1 GB = 1024 MiB）。 **约束限制**: 必须是调用/v1/core/runtime-specs接口返回的当前租户允许的内存规格取值之一。 **取值范围**: 512 - 32768。 **默认取值**: 不涉及。 

        :param memory_size: The memory_size of this CoreRuntimeSpecsReq.
        :type memory_size: int
        """
        self._memory_size = memory_size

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
        if not isinstance(other, CoreRuntimeSpecsReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
