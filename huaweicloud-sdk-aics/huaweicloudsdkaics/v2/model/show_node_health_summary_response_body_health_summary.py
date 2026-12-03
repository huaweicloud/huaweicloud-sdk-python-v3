# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowNodeHealthSummaryResponseBodyHealthSummary:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'healthy': 'int',
        'sub_healthy': 'int',
        'faulty': 'int',
        'maintaining': 'int',
        'total': 'int'
    }

    attribute_map = {
        'healthy': 'healthy',
        'sub_healthy': 'sub_healthy',
        'faulty': 'faulty',
        'maintaining': 'maintaining',
        'total': 'total'
    }

    def __init__(self, healthy=None, sub_healthy=None, faulty=None, maintaining=None, total=None):
        r"""ShowNodeHealthSummaryResponseBodyHealthSummary

        The model defined in huaweicloud sdk

        :param healthy: 健康节点数量
        :type healthy: int
        :param sub_healthy: 亚健康节点数量
        :type sub_healthy: int
        :param faulty: 故障节点数量
        :type faulty: int
        :param maintaining: 运维中节点数量
        :type maintaining: int
        :param total: 节点总数
        :type total: int
        """
        
        

        self._healthy = None
        self._sub_healthy = None
        self._faulty = None
        self._maintaining = None
        self._total = None
        self.discriminator = None

        self.healthy = healthy
        self.sub_healthy = sub_healthy
        self.faulty = faulty
        self.maintaining = maintaining
        self.total = total

    @property
    def healthy(self):
        r"""Gets the healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        健康节点数量

        :return: The healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :rtype: int
        """
        return self._healthy

    @healthy.setter
    def healthy(self, healthy):
        r"""Sets the healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        健康节点数量

        :param healthy: The healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :type healthy: int
        """
        self._healthy = healthy

    @property
    def sub_healthy(self):
        r"""Gets the sub_healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        亚健康节点数量

        :return: The sub_healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :rtype: int
        """
        return self._sub_healthy

    @sub_healthy.setter
    def sub_healthy(self, sub_healthy):
        r"""Sets the sub_healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        亚健康节点数量

        :param sub_healthy: The sub_healthy of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :type sub_healthy: int
        """
        self._sub_healthy = sub_healthy

    @property
    def faulty(self):
        r"""Gets the faulty of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        故障节点数量

        :return: The faulty of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :rtype: int
        """
        return self._faulty

    @faulty.setter
    def faulty(self, faulty):
        r"""Sets the faulty of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        故障节点数量

        :param faulty: The faulty of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :type faulty: int
        """
        self._faulty = faulty

    @property
    def maintaining(self):
        r"""Gets the maintaining of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        运维中节点数量

        :return: The maintaining of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :rtype: int
        """
        return self._maintaining

    @maintaining.setter
    def maintaining(self, maintaining):
        r"""Sets the maintaining of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        运维中节点数量

        :param maintaining: The maintaining of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :type maintaining: int
        """
        self._maintaining = maintaining

    @property
    def total(self):
        r"""Gets the total of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        节点总数

        :return: The total of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this ShowNodeHealthSummaryResponseBodyHealthSummary.

        节点总数

        :param total: The total of this ShowNodeHealthSummaryResponseBodyHealthSummary.
        :type total: int
        """
        self._total = total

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
        if not isinstance(other, ShowNodeHealthSummaryResponseBodyHealthSummary):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
