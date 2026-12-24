# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateLogtankOption:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'loadbalancer_id': 'str',
        'log_group_id': 'str',
        'log_topic_id': 'str'
    }

    attribute_map = {
        'loadbalancer_id': 'loadbalancer_id',
        'log_group_id': 'log_group_id',
        'log_topic_id': 'log_topic_id'
    }

    def __init__(self, loadbalancer_id=None, log_group_id=None, log_topic_id=None):
        r"""CreateLogtankOption

        The model defined in huaweicloud sdk

        :param loadbalancer_id: **参数解释**： 负载均衡器ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type loadbalancer_id: str
        :param log_group_id: **参数解释**： 日志组ID，由其他（非ELB）服务提供。获取方式请参见LTS服务获取日志组ID（云日志服务LTS）。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type log_group_id: str
        :param log_topic_id: **参数解释**： 日志主题ID，由其他（非ELB）服务提供。获取方式请参见LTS服务获取日志主题ID（云日志服务LTS）  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type log_topic_id: str
        """
        
        

        self._loadbalancer_id = None
        self._log_group_id = None
        self._log_topic_id = None
        self.discriminator = None

        self.loadbalancer_id = loadbalancer_id
        self.log_group_id = log_group_id
        self.log_topic_id = log_topic_id

    @property
    def loadbalancer_id(self):
        r"""Gets the loadbalancer_id of this CreateLogtankOption.

        **参数解释**： 负载均衡器ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The loadbalancer_id of this CreateLogtankOption.
        :rtype: str
        """
        return self._loadbalancer_id

    @loadbalancer_id.setter
    def loadbalancer_id(self, loadbalancer_id):
        r"""Sets the loadbalancer_id of this CreateLogtankOption.

        **参数解释**： 负载均衡器ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param loadbalancer_id: The loadbalancer_id of this CreateLogtankOption.
        :type loadbalancer_id: str
        """
        self._loadbalancer_id = loadbalancer_id

    @property
    def log_group_id(self):
        r"""Gets the log_group_id of this CreateLogtankOption.

        **参数解释**： 日志组ID，由其他（非ELB）服务提供。获取方式请参见LTS服务获取日志组ID（云日志服务LTS）。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The log_group_id of this CreateLogtankOption.
        :rtype: str
        """
        return self._log_group_id

    @log_group_id.setter
    def log_group_id(self, log_group_id):
        r"""Sets the log_group_id of this CreateLogtankOption.

        **参数解释**： 日志组ID，由其他（非ELB）服务提供。获取方式请参见LTS服务获取日志组ID（云日志服务LTS）。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param log_group_id: The log_group_id of this CreateLogtankOption.
        :type log_group_id: str
        """
        self._log_group_id = log_group_id

    @property
    def log_topic_id(self):
        r"""Gets the log_topic_id of this CreateLogtankOption.

        **参数解释**： 日志主题ID，由其他（非ELB）服务提供。获取方式请参见LTS服务获取日志主题ID（云日志服务LTS）  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The log_topic_id of this CreateLogtankOption.
        :rtype: str
        """
        return self._log_topic_id

    @log_topic_id.setter
    def log_topic_id(self, log_topic_id):
        r"""Sets the log_topic_id of this CreateLogtankOption.

        **参数解释**： 日志主题ID，由其他（非ELB）服务提供。获取方式请参见LTS服务获取日志主题ID（云日志服务LTS）  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param log_topic_id: The log_topic_id of this CreateLogtankOption.
        :type log_topic_id: str
        """
        self._log_topic_id = log_topic_id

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
        if not isinstance(other, CreateLogtankOption):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
