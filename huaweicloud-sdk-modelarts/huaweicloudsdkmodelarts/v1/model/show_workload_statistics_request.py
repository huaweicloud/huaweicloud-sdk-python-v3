# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowWorkloadStatisticsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'pool_name': 'str',
        'hostip': 'list[str]'
    }

    attribute_map = {
        'pool_name': 'pool_name',
        'hostip': 'hostip'
    }

    def __init__(self, pool_name=None, hostip=None):
        r"""ShowWorkloadStatisticsRequest

        The model defined in huaweicloud sdk

        :param pool_name: **参数解释**：作业所属的资源池。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type pool_name: str
        :param hostip: **参数解释**：节点IP地址，用于过滤在该节点上运行的workload。支持多个IP，传递多个参数或用逗号分隔. **约束限制**：指定此参数时，不支持分页（limit/offset会被忽略）。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type hostip: list[str]
        """
        
        

        self._pool_name = None
        self._hostip = None
        self.discriminator = None

        self.pool_name = pool_name
        if hostip is not None:
            self.hostip = hostip

    @property
    def pool_name(self):
        r"""Gets the pool_name of this ShowWorkloadStatisticsRequest.

        **参数解释**：作业所属的资源池。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The pool_name of this ShowWorkloadStatisticsRequest.
        :rtype: str
        """
        return self._pool_name

    @pool_name.setter
    def pool_name(self, pool_name):
        r"""Sets the pool_name of this ShowWorkloadStatisticsRequest.

        **参数解释**：作业所属的资源池。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param pool_name: The pool_name of this ShowWorkloadStatisticsRequest.
        :type pool_name: str
        """
        self._pool_name = pool_name

    @property
    def hostip(self):
        r"""Gets the hostip of this ShowWorkloadStatisticsRequest.

        **参数解释**：节点IP地址，用于过滤在该节点上运行的workload。支持多个IP，传递多个参数或用逗号分隔. **约束限制**：指定此参数时，不支持分页（limit/offset会被忽略）。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The hostip of this ShowWorkloadStatisticsRequest.
        :rtype: list[str]
        """
        return self._hostip

    @hostip.setter
    def hostip(self, hostip):
        r"""Sets the hostip of this ShowWorkloadStatisticsRequest.

        **参数解释**：节点IP地址，用于过滤在该节点上运行的workload。支持多个IP，传递多个参数或用逗号分隔. **约束限制**：指定此参数时，不支持分页（limit/offset会被忽略）。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param hostip: The hostip of this ShowWorkloadStatisticsRequest.
        :type hostip: list[str]
        """
        self._hostip = hostip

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
        if not isinstance(other, ShowWorkloadStatisticsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
