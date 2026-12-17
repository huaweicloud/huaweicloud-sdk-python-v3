# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ResourceSummary:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cpu': 'CpuResource',
        'gpu': 'list[ResourceQuantity]',
        'npu': 'list[ResourceQuantity]',
        'memory': 'MemoryResource'
    }

    attribute_map = {
        'cpu': 'cpu',
        'gpu': 'gpu',
        'npu': 'npu',
        'memory': 'memory'
    }

    def __init__(self, cpu=None, gpu=None, npu=None, memory=None):
        r"""ResourceSummary

        The model defined in huaweicloud sdk

        :param cpu: 
        :type cpu: :class:`huaweicloudsdkmodelarts.v1.CpuResource`
        :param gpu: **参数解释：** GPU资源列表。 **取值范围：** 不涉及。
        :type gpu: list[:class:`huaweicloudsdkmodelarts.v1.ResourceQuantity`]
        :param npu: **参数解释：** NPU资源列表。 **取值范围：** 不涉及。
        :type npu: list[:class:`huaweicloudsdkmodelarts.v1.ResourceQuantity`]
        :param memory: 
        :type memory: :class:`huaweicloudsdkmodelarts.v1.MemoryResource`
        """
        
        

        self._cpu = None
        self._gpu = None
        self._npu = None
        self._memory = None
        self.discriminator = None

        if cpu is not None:
            self.cpu = cpu
        if gpu is not None:
            self.gpu = gpu
        if npu is not None:
            self.npu = npu
        if memory is not None:
            self.memory = memory

    @property
    def cpu(self):
        r"""Gets the cpu of this ResourceSummary.

        :return: The cpu of this ResourceSummary.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.CpuResource`
        """
        return self._cpu

    @cpu.setter
    def cpu(self, cpu):
        r"""Sets the cpu of this ResourceSummary.

        :param cpu: The cpu of this ResourceSummary.
        :type cpu: :class:`huaweicloudsdkmodelarts.v1.CpuResource`
        """
        self._cpu = cpu

    @property
    def gpu(self):
        r"""Gets the gpu of this ResourceSummary.

        **参数解释：** GPU资源列表。 **取值范围：** 不涉及。

        :return: The gpu of this ResourceSummary.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.ResourceQuantity`]
        """
        return self._gpu

    @gpu.setter
    def gpu(self, gpu):
        r"""Sets the gpu of this ResourceSummary.

        **参数解释：** GPU资源列表。 **取值范围：** 不涉及。

        :param gpu: The gpu of this ResourceSummary.
        :type gpu: list[:class:`huaweicloudsdkmodelarts.v1.ResourceQuantity`]
        """
        self._gpu = gpu

    @property
    def npu(self):
        r"""Gets the npu of this ResourceSummary.

        **参数解释：** NPU资源列表。 **取值范围：** 不涉及。

        :return: The npu of this ResourceSummary.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.ResourceQuantity`]
        """
        return self._npu

    @npu.setter
    def npu(self, npu):
        r"""Sets the npu of this ResourceSummary.

        **参数解释：** NPU资源列表。 **取值范围：** 不涉及。

        :param npu: The npu of this ResourceSummary.
        :type npu: list[:class:`huaweicloudsdkmodelarts.v1.ResourceQuantity`]
        """
        self._npu = npu

    @property
    def memory(self):
        r"""Gets the memory of this ResourceSummary.

        :return: The memory of this ResourceSummary.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.MemoryResource`
        """
        return self._memory

    @memory.setter
    def memory(self, memory):
        r"""Sets the memory of this ResourceSummary.

        :param memory: The memory of this ResourceSummary.
        :type memory: :class:`huaweicloudsdkmodelarts.v1.MemoryResource`
        """
        self._memory = memory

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
        if not isinstance(other, ResourceSummary):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
