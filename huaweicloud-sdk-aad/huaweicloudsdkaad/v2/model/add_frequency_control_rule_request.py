# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AddFrequencyControlRuleRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'domain_name': 'str',
        'overseas_type': 'int',
        'body': 'AddFrequencyControlRuleRequestBody'
    }

    attribute_map = {
        'domain_name': 'domain_name',
        'overseas_type': 'overseas_type',
        'body': 'body'
    }

    def __init__(self, domain_name=None, overseas_type=None, body=None):
        r"""AddFrequencyControlRuleRequest

        The model defined in huaweicloud sdk

        :param domain_name: 域名。
        :type domain_name: str
        :param overseas_type: 实例类型。 - 0：大陆。 - 1：海外。
        :type overseas_type: int
        :param body: Body of the AddFrequencyControlRuleRequest
        :type body: :class:`huaweicloudsdkaad.v2.AddFrequencyControlRuleRequestBody`
        """
        
        

        self._domain_name = None
        self._overseas_type = None
        self._body = None
        self.discriminator = None

        self.domain_name = domain_name
        if overseas_type is not None:
            self.overseas_type = overseas_type
        if body is not None:
            self.body = body

    @property
    def domain_name(self):
        r"""Gets the domain_name of this AddFrequencyControlRuleRequest.

        域名。

        :return: The domain_name of this AddFrequencyControlRuleRequest.
        :rtype: str
        """
        return self._domain_name

    @domain_name.setter
    def domain_name(self, domain_name):
        r"""Sets the domain_name of this AddFrequencyControlRuleRequest.

        域名。

        :param domain_name: The domain_name of this AddFrequencyControlRuleRequest.
        :type domain_name: str
        """
        self._domain_name = domain_name

    @property
    def overseas_type(self):
        r"""Gets the overseas_type of this AddFrequencyControlRuleRequest.

        实例类型。 - 0：大陆。 - 1：海外。

        :return: The overseas_type of this AddFrequencyControlRuleRequest.
        :rtype: int
        """
        return self._overseas_type

    @overseas_type.setter
    def overseas_type(self, overseas_type):
        r"""Sets the overseas_type of this AddFrequencyControlRuleRequest.

        实例类型。 - 0：大陆。 - 1：海外。

        :param overseas_type: The overseas_type of this AddFrequencyControlRuleRequest.
        :type overseas_type: int
        """
        self._overseas_type = overseas_type

    @property
    def body(self):
        r"""Gets the body of this AddFrequencyControlRuleRequest.

        :return: The body of this AddFrequencyControlRuleRequest.
        :rtype: :class:`huaweicloudsdkaad.v2.AddFrequencyControlRuleRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this AddFrequencyControlRuleRequest.

        :param body: The body of this AddFrequencyControlRuleRequest.
        :type body: :class:`huaweicloudsdkaad.v2.AddFrequencyControlRuleRequestBody`
        """
        self._body = body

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
        if not isinstance(other, AddFrequencyControlRuleRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
