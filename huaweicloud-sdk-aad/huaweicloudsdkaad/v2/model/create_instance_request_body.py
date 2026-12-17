# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateInstanceRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'ip_type': 'int',
        'resource_region': 'str',
        'basic_bandwidth': 'int',
        'elastic_bandwidth': 'int',
        'protection_package': 'str',
        'instance_access_type': 'str',
        'protected_domain': 'int',
        'forwarding_rule': 'int',
        'basic_qps': 'int',
        'duration': 'int',
        'amount': 'int',
        'instance_name': 'str',
        'service_bandwidth': 'int',
        'period_type': 'int',
        'enterprise_project_id': 'str',
        'elastic_service_bandwidth_type': 'int',
        'elastic_service_bandwidth': 'int'
    }

    attribute_map = {
        'ip_type': 'ip_type',
        'resource_region': 'resource_region',
        'basic_bandwidth': 'basic_bandwidth',
        'elastic_bandwidth': 'elastic_bandwidth',
        'protection_package': 'protection_package',
        'instance_access_type': 'instance_access_type',
        'protected_domain': 'protected_domain',
        'forwarding_rule': 'forwarding_rule',
        'basic_qps': 'basic_qps',
        'duration': 'duration',
        'amount': 'amount',
        'instance_name': 'instance_name',
        'service_bandwidth': 'service_bandwidth',
        'period_type': 'period_type',
        'enterprise_project_id': 'enterprise_project_id',
        'elastic_service_bandwidth_type': 'elastic_service_bandwidth_type',
        'elastic_service_bandwidth': 'elastic_service_bandwidth'
    }

    def __init__(self, ip_type=None, resource_region=None, basic_bandwidth=None, elastic_bandwidth=None, protection_package=None, instance_access_type=None, protected_domain=None, forwarding_rule=None, basic_qps=None, duration=None, amount=None, instance_name=None, service_bandwidth=None, period_type=None, enterprise_project_id=None, elastic_service_bandwidth_type=None, elastic_service_bandwidth=None):
        r"""CreateInstanceRequestBody

        The model defined in huaweicloud sdk

        :param ip_type: ip类型：0-IPV4,1-IPV6。当resource_region为asia_pacific时，ip_type仅支持0-IPV4。
        :type ip_type: int
        :param resource_region: 资源区域：north_china-华北、east_china-华东、asia_pacific-亚太。
        :type resource_region: str
        :param basic_bandwidth: 保底带宽。当resource_region为north_china、east_china时，basic_bandwidth不可为空；当resource_region为asia_pacific时，basic_bandwidth必须为空。
        :type basic_bandwidth: int
        :param elastic_bandwidth: 弹性带宽。当resource_region为north_china、east_china时，elastic_bandwidth不可为空；当resource_region为asia_pacific时，elastic_bandwidth必须为空。
        :type elastic_bandwidth: int
        :param protection_package: 防护套餐：basic-保险防护，unlimited-无限防护。当resource_region为asia_pacific时，protection_package不可为空，当resource_region不为asia_pacific时，protection_package必须为空。
        :type protection_package: str
        :param instance_access_type: 实例接入类型：0-网站类，1-IP接入。
        :type instance_access_type: str
        :param protected_domain: 防护域名数，步长为5。当instance_access_type为1-IP接入时，protected_domain必须为空，当instance_access_type为0-网站类时，protected_domain不可为空；当resource_region为north_china、east_china时，protected_domain取值范围[50,500]，当resource_region为asia_pacific时，protected_domain取值范围[10,200]。
        :type protected_domain: int
        :param forwarding_rule: 转发规则数，步长为5。当instance_access_type为1-IP接入时，forwarding_rule不可为空，当instance_access_type为0-网站类时，forwarding_rule必须为空；当resource_region为north_china、east_china时，forwarding_rule取值范围[50,500]，当resource_region为asia_pacific时，forwarding_rule取值范围[5,200]。
        :type forwarding_rule: int
        :param basic_qps: 业务qps。当instance_access_type为1-IP接入时，basic_qps必须为空，当instance_access_type为0-网站类时，basic_qps不可为空；当resource_region为north_china、east_china时，basic_qps取值范围[3000,100000]，当resource_region为asia_pacific时，basic_qps取值范围[1000,100000]。
        :type basic_qps: int
        :param duration: 订购时长, 月：1,2,3,4,5,6,7,8,9个月，年：1年。
        :type duration: int
        :param amount: 购买数量。
        :type amount: int
        :param instance_name: 实例名称。一次创建多个实例时，系统会自动在实例名后增加后缀，例如：CAD-0001。
        :type instance_name: str
        :param service_bandwidth: 业务带宽。
        :type service_bandwidth: int
        :param period_type: 订购周期类型：2：月；3：年。
        :type period_type: int
        :param enterprise_project_id: 企业项目id。
        :type enterprise_project_id: str
        :param elastic_service_bandwidth_type: 弹性业务带宽类型, 置空表示不开启，2-日95，3-月95。当resource_region为north_china、east_china时，仅支持月95。
        :type elastic_service_bandwidth_type: int
        :param elastic_service_bandwidth: 弹性业务带宽增加值
        :type elastic_service_bandwidth: int
        """
        
        

        self._ip_type = None
        self._resource_region = None
        self._basic_bandwidth = None
        self._elastic_bandwidth = None
        self._protection_package = None
        self._instance_access_type = None
        self._protected_domain = None
        self._forwarding_rule = None
        self._basic_qps = None
        self._duration = None
        self._amount = None
        self._instance_name = None
        self._service_bandwidth = None
        self._period_type = None
        self._enterprise_project_id = None
        self._elastic_service_bandwidth_type = None
        self._elastic_service_bandwidth = None
        self.discriminator = None

        self.ip_type = ip_type
        self.resource_region = resource_region
        if basic_bandwidth is not None:
            self.basic_bandwidth = basic_bandwidth
        if elastic_bandwidth is not None:
            self.elastic_bandwidth = elastic_bandwidth
        if protection_package is not None:
            self.protection_package = protection_package
        self.instance_access_type = instance_access_type
        if protected_domain is not None:
            self.protected_domain = protected_domain
        if forwarding_rule is not None:
            self.forwarding_rule = forwarding_rule
        if basic_qps is not None:
            self.basic_qps = basic_qps
        self.duration = duration
        self.amount = amount
        self.instance_name = instance_name
        self.service_bandwidth = service_bandwidth
        self.period_type = period_type
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if elastic_service_bandwidth_type is not None:
            self.elastic_service_bandwidth_type = elastic_service_bandwidth_type
        if elastic_service_bandwidth is not None:
            self.elastic_service_bandwidth = elastic_service_bandwidth

    @property
    def ip_type(self):
        r"""Gets the ip_type of this CreateInstanceRequestBody.

        ip类型：0-IPV4,1-IPV6。当resource_region为asia_pacific时，ip_type仅支持0-IPV4。

        :return: The ip_type of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._ip_type

    @ip_type.setter
    def ip_type(self, ip_type):
        r"""Sets the ip_type of this CreateInstanceRequestBody.

        ip类型：0-IPV4,1-IPV6。当resource_region为asia_pacific时，ip_type仅支持0-IPV4。

        :param ip_type: The ip_type of this CreateInstanceRequestBody.
        :type ip_type: int
        """
        self._ip_type = ip_type

    @property
    def resource_region(self):
        r"""Gets the resource_region of this CreateInstanceRequestBody.

        资源区域：north_china-华北、east_china-华东、asia_pacific-亚太。

        :return: The resource_region of this CreateInstanceRequestBody.
        :rtype: str
        """
        return self._resource_region

    @resource_region.setter
    def resource_region(self, resource_region):
        r"""Sets the resource_region of this CreateInstanceRequestBody.

        资源区域：north_china-华北、east_china-华东、asia_pacific-亚太。

        :param resource_region: The resource_region of this CreateInstanceRequestBody.
        :type resource_region: str
        """
        self._resource_region = resource_region

    @property
    def basic_bandwidth(self):
        r"""Gets the basic_bandwidth of this CreateInstanceRequestBody.

        保底带宽。当resource_region为north_china、east_china时，basic_bandwidth不可为空；当resource_region为asia_pacific时，basic_bandwidth必须为空。

        :return: The basic_bandwidth of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._basic_bandwidth

    @basic_bandwidth.setter
    def basic_bandwidth(self, basic_bandwidth):
        r"""Sets the basic_bandwidth of this CreateInstanceRequestBody.

        保底带宽。当resource_region为north_china、east_china时，basic_bandwidth不可为空；当resource_region为asia_pacific时，basic_bandwidth必须为空。

        :param basic_bandwidth: The basic_bandwidth of this CreateInstanceRequestBody.
        :type basic_bandwidth: int
        """
        self._basic_bandwidth = basic_bandwidth

    @property
    def elastic_bandwidth(self):
        r"""Gets the elastic_bandwidth of this CreateInstanceRequestBody.

        弹性带宽。当resource_region为north_china、east_china时，elastic_bandwidth不可为空；当resource_region为asia_pacific时，elastic_bandwidth必须为空。

        :return: The elastic_bandwidth of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._elastic_bandwidth

    @elastic_bandwidth.setter
    def elastic_bandwidth(self, elastic_bandwidth):
        r"""Sets the elastic_bandwidth of this CreateInstanceRequestBody.

        弹性带宽。当resource_region为north_china、east_china时，elastic_bandwidth不可为空；当resource_region为asia_pacific时，elastic_bandwidth必须为空。

        :param elastic_bandwidth: The elastic_bandwidth of this CreateInstanceRequestBody.
        :type elastic_bandwidth: int
        """
        self._elastic_bandwidth = elastic_bandwidth

    @property
    def protection_package(self):
        r"""Gets the protection_package of this CreateInstanceRequestBody.

        防护套餐：basic-保险防护，unlimited-无限防护。当resource_region为asia_pacific时，protection_package不可为空，当resource_region不为asia_pacific时，protection_package必须为空。

        :return: The protection_package of this CreateInstanceRequestBody.
        :rtype: str
        """
        return self._protection_package

    @protection_package.setter
    def protection_package(self, protection_package):
        r"""Sets the protection_package of this CreateInstanceRequestBody.

        防护套餐：basic-保险防护，unlimited-无限防护。当resource_region为asia_pacific时，protection_package不可为空，当resource_region不为asia_pacific时，protection_package必须为空。

        :param protection_package: The protection_package of this CreateInstanceRequestBody.
        :type protection_package: str
        """
        self._protection_package = protection_package

    @property
    def instance_access_type(self):
        r"""Gets the instance_access_type of this CreateInstanceRequestBody.

        实例接入类型：0-网站类，1-IP接入。

        :return: The instance_access_type of this CreateInstanceRequestBody.
        :rtype: str
        """
        return self._instance_access_type

    @instance_access_type.setter
    def instance_access_type(self, instance_access_type):
        r"""Sets the instance_access_type of this CreateInstanceRequestBody.

        实例接入类型：0-网站类，1-IP接入。

        :param instance_access_type: The instance_access_type of this CreateInstanceRequestBody.
        :type instance_access_type: str
        """
        self._instance_access_type = instance_access_type

    @property
    def protected_domain(self):
        r"""Gets the protected_domain of this CreateInstanceRequestBody.

        防护域名数，步长为5。当instance_access_type为1-IP接入时，protected_domain必须为空，当instance_access_type为0-网站类时，protected_domain不可为空；当resource_region为north_china、east_china时，protected_domain取值范围[50,500]，当resource_region为asia_pacific时，protected_domain取值范围[10,200]。

        :return: The protected_domain of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._protected_domain

    @protected_domain.setter
    def protected_domain(self, protected_domain):
        r"""Sets the protected_domain of this CreateInstanceRequestBody.

        防护域名数，步长为5。当instance_access_type为1-IP接入时，protected_domain必须为空，当instance_access_type为0-网站类时，protected_domain不可为空；当resource_region为north_china、east_china时，protected_domain取值范围[50,500]，当resource_region为asia_pacific时，protected_domain取值范围[10,200]。

        :param protected_domain: The protected_domain of this CreateInstanceRequestBody.
        :type protected_domain: int
        """
        self._protected_domain = protected_domain

    @property
    def forwarding_rule(self):
        r"""Gets the forwarding_rule of this CreateInstanceRequestBody.

        转发规则数，步长为5。当instance_access_type为1-IP接入时，forwarding_rule不可为空，当instance_access_type为0-网站类时，forwarding_rule必须为空；当resource_region为north_china、east_china时，forwarding_rule取值范围[50,500]，当resource_region为asia_pacific时，forwarding_rule取值范围[5,200]。

        :return: The forwarding_rule of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._forwarding_rule

    @forwarding_rule.setter
    def forwarding_rule(self, forwarding_rule):
        r"""Sets the forwarding_rule of this CreateInstanceRequestBody.

        转发规则数，步长为5。当instance_access_type为1-IP接入时，forwarding_rule不可为空，当instance_access_type为0-网站类时，forwarding_rule必须为空；当resource_region为north_china、east_china时，forwarding_rule取值范围[50,500]，当resource_region为asia_pacific时，forwarding_rule取值范围[5,200]。

        :param forwarding_rule: The forwarding_rule of this CreateInstanceRequestBody.
        :type forwarding_rule: int
        """
        self._forwarding_rule = forwarding_rule

    @property
    def basic_qps(self):
        r"""Gets the basic_qps of this CreateInstanceRequestBody.

        业务qps。当instance_access_type为1-IP接入时，basic_qps必须为空，当instance_access_type为0-网站类时，basic_qps不可为空；当resource_region为north_china、east_china时，basic_qps取值范围[3000,100000]，当resource_region为asia_pacific时，basic_qps取值范围[1000,100000]。

        :return: The basic_qps of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._basic_qps

    @basic_qps.setter
    def basic_qps(self, basic_qps):
        r"""Sets the basic_qps of this CreateInstanceRequestBody.

        业务qps。当instance_access_type为1-IP接入时，basic_qps必须为空，当instance_access_type为0-网站类时，basic_qps不可为空；当resource_region为north_china、east_china时，basic_qps取值范围[3000,100000]，当resource_region为asia_pacific时，basic_qps取值范围[1000,100000]。

        :param basic_qps: The basic_qps of this CreateInstanceRequestBody.
        :type basic_qps: int
        """
        self._basic_qps = basic_qps

    @property
    def duration(self):
        r"""Gets the duration of this CreateInstanceRequestBody.

        订购时长, 月：1,2,3,4,5,6,7,8,9个月，年：1年。

        :return: The duration of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._duration

    @duration.setter
    def duration(self, duration):
        r"""Sets the duration of this CreateInstanceRequestBody.

        订购时长, 月：1,2,3,4,5,6,7,8,9个月，年：1年。

        :param duration: The duration of this CreateInstanceRequestBody.
        :type duration: int
        """
        self._duration = duration

    @property
    def amount(self):
        r"""Gets the amount of this CreateInstanceRequestBody.

        购买数量。

        :return: The amount of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._amount

    @amount.setter
    def amount(self, amount):
        r"""Sets the amount of this CreateInstanceRequestBody.

        购买数量。

        :param amount: The amount of this CreateInstanceRequestBody.
        :type amount: int
        """
        self._amount = amount

    @property
    def instance_name(self):
        r"""Gets the instance_name of this CreateInstanceRequestBody.

        实例名称。一次创建多个实例时，系统会自动在实例名后增加后缀，例如：CAD-0001。

        :return: The instance_name of this CreateInstanceRequestBody.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this CreateInstanceRequestBody.

        实例名称。一次创建多个实例时，系统会自动在实例名后增加后缀，例如：CAD-0001。

        :param instance_name: The instance_name of this CreateInstanceRequestBody.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def service_bandwidth(self):
        r"""Gets the service_bandwidth of this CreateInstanceRequestBody.

        业务带宽。

        :return: The service_bandwidth of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._service_bandwidth

    @service_bandwidth.setter
    def service_bandwidth(self, service_bandwidth):
        r"""Sets the service_bandwidth of this CreateInstanceRequestBody.

        业务带宽。

        :param service_bandwidth: The service_bandwidth of this CreateInstanceRequestBody.
        :type service_bandwidth: int
        """
        self._service_bandwidth = service_bandwidth

    @property
    def period_type(self):
        r"""Gets the period_type of this CreateInstanceRequestBody.

        订购周期类型：2：月；3：年。

        :return: The period_type of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._period_type

    @period_type.setter
    def period_type(self, period_type):
        r"""Sets the period_type of this CreateInstanceRequestBody.

        订购周期类型：2：月；3：年。

        :param period_type: The period_type of this CreateInstanceRequestBody.
        :type period_type: int
        """
        self._period_type = period_type

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this CreateInstanceRequestBody.

        企业项目id。

        :return: The enterprise_project_id of this CreateInstanceRequestBody.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this CreateInstanceRequestBody.

        企业项目id。

        :param enterprise_project_id: The enterprise_project_id of this CreateInstanceRequestBody.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def elastic_service_bandwidth_type(self):
        r"""Gets the elastic_service_bandwidth_type of this CreateInstanceRequestBody.

        弹性业务带宽类型, 置空表示不开启，2-日95，3-月95。当resource_region为north_china、east_china时，仅支持月95。

        :return: The elastic_service_bandwidth_type of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._elastic_service_bandwidth_type

    @elastic_service_bandwidth_type.setter
    def elastic_service_bandwidth_type(self, elastic_service_bandwidth_type):
        r"""Sets the elastic_service_bandwidth_type of this CreateInstanceRequestBody.

        弹性业务带宽类型, 置空表示不开启，2-日95，3-月95。当resource_region为north_china、east_china时，仅支持月95。

        :param elastic_service_bandwidth_type: The elastic_service_bandwidth_type of this CreateInstanceRequestBody.
        :type elastic_service_bandwidth_type: int
        """
        self._elastic_service_bandwidth_type = elastic_service_bandwidth_type

    @property
    def elastic_service_bandwidth(self):
        r"""Gets the elastic_service_bandwidth of this CreateInstanceRequestBody.

        弹性业务带宽增加值

        :return: The elastic_service_bandwidth of this CreateInstanceRequestBody.
        :rtype: int
        """
        return self._elastic_service_bandwidth

    @elastic_service_bandwidth.setter
    def elastic_service_bandwidth(self, elastic_service_bandwidth):
        r"""Sets the elastic_service_bandwidth of this CreateInstanceRequestBody.

        弹性业务带宽增加值

        :param elastic_service_bandwidth: The elastic_service_bandwidth of this CreateInstanceRequestBody.
        :type elastic_service_bandwidth: int
        """
        self._elastic_service_bandwidth = elastic_service_bandwidth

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
        if not isinstance(other, CreateInstanceRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
