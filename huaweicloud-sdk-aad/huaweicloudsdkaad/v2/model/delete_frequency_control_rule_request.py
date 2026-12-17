# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DeleteFrequencyControlRuleRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'policy_id': 'str',
        'domain_name': 'str',
        'overseas_type': 'str'
    }

    attribute_map = {
        'policy_id': 'policy_id',
        'domain_name': 'domain_name',
        'overseas_type': 'overseas_type'
    }

    def __init__(self, policy_id=None, domain_name=None, overseas_type=None):
        r"""DeleteFrequencyControlRuleRequest

        The model defined in huaweicloud sdk

        :param policy_id: 规则id。
        :type policy_id: str
        :param domain_name: 域名。
        :type domain_name: str
        :param overseas_type: 实例类型。 - 0：大陆。 - 1：海外。
        :type overseas_type: str
        """
        
        

        self._policy_id = None
        self._domain_name = None
        self._overseas_type = None
        self.discriminator = None

        self.policy_id = policy_id
        self.domain_name = domain_name
        if overseas_type is not None:
            self.overseas_type = overseas_type

    @property
    def policy_id(self):
        r"""Gets the policy_id of this DeleteFrequencyControlRuleRequest.

        规则id。

        :return: The policy_id of this DeleteFrequencyControlRuleRequest.
        :rtype: str
        """
        return self._policy_id

    @policy_id.setter
    def policy_id(self, policy_id):
        r"""Sets the policy_id of this DeleteFrequencyControlRuleRequest.

        规则id。

        :param policy_id: The policy_id of this DeleteFrequencyControlRuleRequest.
        :type policy_id: str
        """
        self._policy_id = policy_id

    @property
    def domain_name(self):
        r"""Gets the domain_name of this DeleteFrequencyControlRuleRequest.

        域名。

        :return: The domain_name of this DeleteFrequencyControlRuleRequest.
        :rtype: str
        """
        return self._domain_name

    @domain_name.setter
    def domain_name(self, domain_name):
        r"""Sets the domain_name of this DeleteFrequencyControlRuleRequest.

        域名。

        :param domain_name: The domain_name of this DeleteFrequencyControlRuleRequest.
        :type domain_name: str
        """
        self._domain_name = domain_name

    @property
    def overseas_type(self):
        r"""Gets the overseas_type of this DeleteFrequencyControlRuleRequest.

        实例类型。 - 0：大陆。 - 1：海外。

        :return: The overseas_type of this DeleteFrequencyControlRuleRequest.
        :rtype: str
        """
        return self._overseas_type

    @overseas_type.setter
    def overseas_type(self, overseas_type):
        r"""Sets the overseas_type of this DeleteFrequencyControlRuleRequest.

        实例类型。 - 0：大陆。 - 1：海外。

        :param overseas_type: The overseas_type of this DeleteFrequencyControlRuleRequest.
        :type overseas_type: str
        """
        self._overseas_type = overseas_type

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
        if not isinstance(other, DeleteFrequencyControlRuleRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
